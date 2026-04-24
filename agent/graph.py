"""
LangGraph nodes, graph builder, and high-level chat functions.
"""

import json, re, hashlib

from langgraph.graph import StateGraph, START, END

from config.settings import (
    MODEL, MAX_CONTEXT_TOKENS, TOKEN_BUDGET,
    SHORT_TERM_PCT, LONG_TERM_PCT, EPISODIC_PCT, SEMANTIC_PCT,
    client, count_tokens, budget_for,
)
from memory import ShortTermMemory, LongTermMemory, EpisodicMemory, SemanticMemory
from agent.state import MemoryState

# ============================================================
# GLOBAL MEMORY INSTANCES
# ============================================================

short_term = ShortTermMemory()
long_term  = LongTermMemory()
episodic   = EpisodicMemory()
semantic   = SemanticMemory()

# ============================================================
# LANGGRAPH NODES
# ============================================================


def retrieve_memory(state: MemoryState) -> dict:
    """Memory router: load all 4 memory types into state."""
    query = state["user_input"]

    st_ctx = short_term.get_context(budget_for(SHORT_TERM_PCT))
    lt_ctx = long_term.get_context(budget_for(LONG_TERM_PCT))
    ep_ctx = episodic.get_context(query, budget_for(EPISODIC_PCT))
    sm_ctx = semantic.get_context(query, budget_for(SEMANTIC_PCT))

    total_used = sum(count_tokens(c) for c in [st_ctx, lt_ctx, ep_ctx, sm_ctx])

    return {
        "user_profile": long_term.profile,
        "episodes": episodic.find_similar(query, k=3),
        "semantic_hits": semantic.query(query, k=3),
        "short_term_ctx": st_ctx,
        "long_term_ctx": lt_ctx,
        "episodic_ctx": ep_ctx,
        "semantic_ctx": sm_ctx,
        "memory_budget": TOKEN_BUDGET - total_used,
    }


def build_prompt_and_respond(state: MemoryState) -> dict:
    """Inject memory into prompt and call LLM."""
    system_parts = [
        "You are a helpful AI assistant with persistent memory.",
        "You remember user preferences, past interactions, and domain knowledge.",
        "Always use your memory to give personalized, contextual responses.",
        "If the user corrects a previous fact, acknowledge the correction.",
    ]

    if state.get("long_term_ctx"):
        system_parts.append(f"\n{state['long_term_ctx']}")
    if state.get("episodic_ctx"):
        system_parts.append(f"\n{state['episodic_ctx']}")
    if state.get("semantic_ctx"):
        system_parts.append(f"\n{state['semantic_ctx']}")
    if state.get("short_term_ctx"):
        system_parts.append(f"\n[Recent Conversation]\n{state['short_term_ctx']}")

    system_msg = "\n".join(system_parts)

    messages = [
        {"role": "system", "content": system_msg},
        {"role": "user", "content": state["user_input"]},
    ]

    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=1024,
    )
    answer = resp.choices[0].message.content.strip()

    # Add to short-term buffer
    short_term.add("user", state["user_input"])
    short_term.add("assistant", answer)

    return {"response": answer}


def extract_and_save(state: MemoryState) -> dict:
    """Extract facts from conversation and save to long-term + episodic."""
    conversation = f"User: {state['user_input']}\nAssistant: {state['response']}"

    # Use LLM to extract profile facts
    extraction_prompt = (
        "Extract user profile facts from this conversation as JSON key-value pairs.\n"
        "Only extract clear, explicit user preferences or personal information.\n"
        "If the user CORRECTS a previous fact, use the NEW value only.\n"
        "Return ONLY valid JSON object or {} if no facts found.\n"
        "Example: {\"preferred_language\": \"Python\", \"allergy\": \"đậu nành\"}\n\n"
        f"Current profile: {json.dumps(long_term.profile, ensure_ascii=False)}\n\n"
        f"Conversation:\n{conversation}"
    )

    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": extraction_prompt}],
        max_tokens=300,
    )
    raw = resp.choices[0].message.content.strip()

    # Parse extracted facts
    facts = {}
    try:
        match = re.search(r'\{[^}]*\}', raw, re.DOTALL)
        if match:
            facts = json.loads(match.group())
    except (json.JSONDecodeError, AttributeError):
        pass

    if facts:
        long_term.update_facts(facts)

    # Save episodic memory
    episodic.add_episode(
        task=state["user_input"][:100],
        trajectory="Retrieved memory, generated response",
        outcome=state["response"][:200],
        reflection=f"Facts extracted: {list(facts.keys()) if facts else 'none'}",
    )

    # Add to semantic memory for future retrieval
    doc_id = hashlib.md5(conversation.encode()).hexdigest()[:12]
    semantic.add_knowledge(doc_id, conversation, {"type": "conversation"})

    return {"extracted_facts": facts, "episode_saved": True}


# ============================================================
# BUILD LANGGRAPH
# ============================================================


def build_graph():
    graph = StateGraph(MemoryState)

    graph.add_node("retrieve_memory", retrieve_memory)
    graph.add_node("respond", build_prompt_and_respond)
    graph.add_node("save_memory", extract_and_save)

    graph.add_edge(START, "retrieve_memory")
    graph.add_edge("retrieve_memory", "respond")
    graph.add_edge("respond", "save_memory")
    graph.add_edge("save_memory", END)

    return graph.compile()


agent_graph = build_graph()


# ============================================================
# HIGH-LEVEL CHAT FUNCTIONS
# ============================================================


def chat_with_memory(user_input: str) -> str:
    """Run the memory agent for a single user turn."""
    result = agent_graph.invoke({
        "messages": [],
        "user_input": user_input,
        "user_profile": {},
        "episodes": [],
        "semantic_hits": [],
        "memory_budget": TOKEN_BUDGET,
        "short_term_ctx": "",
        "long_term_ctx": "",
        "episodic_ctx": "",
        "semantic_ctx": "",
        "response": "",
        "extracted_facts": {},
        "episode_saved": False,
    })
    return result["response"]


def chat_without_memory(user_input: str) -> str:
    """Stateless agent: no memory, just LLM call."""
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": user_input},
        ],
        max_tokens=1024,
    )
    return resp.choices[0].message.content.strip()


def reset_all_memory():
    """Clear all memory stores for fresh benchmark runs."""
    short_term.clear()
    long_term.clear()
    episodic.clear()
    semantic.clear()
