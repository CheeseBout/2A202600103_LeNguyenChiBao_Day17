"""
LangGraph MemoryState definition.
"""

from typing import TypedDict


class MemoryState(TypedDict):
    messages: list              # conversation messages
    user_input: str             # current user query
    user_profile: dict          # long-term profile
    episodes: list              # episodic hits
    semantic_hits: list         # semantic search results
    memory_budget: int          # remaining token budget
    short_term_ctx: str         # rendered short-term context
    long_term_ctx: str          # rendered long-term context
    episodic_ctx: str           # rendered episodic context
    semantic_ctx: str           # rendered semantic context
    response: str               # agent response
    extracted_facts: dict       # facts extracted from conversation
    episode_saved: bool         # whether episode was saved
