"""
Short-term Memory — Sliding-window conversation buffer.
"""

from config.settings import client, MODEL, trim_to_budget


class ShortTermMemory:
    """Sliding window buffer keeping system + summary + last K turns."""

    def __init__(self, max_turns: int = 20):
        self.messages: list[dict] = []
        self.max_turns = max_turns
        self.summary: str = ""

    def add(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})
        if len(self.messages) > self.max_turns:
            self._summarize_old()

    def _summarize_old(self):
        old = self.messages[: len(self.messages) - self.max_turns // 2]
        text = "\n".join(f"{m['role']}: {m['content']}" for m in old)
        summary_prompt = (
            "Summarize the following conversation in 2-3 sentences, "
            "keeping key facts and user preferences:\n\n" + text
        )
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": summary_prompt}],
            max_tokens=200,
        )
        self.summary = resp.choices[0].message.content.strip()
        self.messages = self.messages[len(old):]

    def get_context(self, budget_tokens: int) -> str:
        parts = []
        if self.summary:
            parts.append(f"[Conversation Summary]: {self.summary}")
        for m in self.messages:
            parts.append(f"{m['role']}: {m['content']}")
        return trim_to_budget("\n".join(parts), budget_tokens)

    def clear(self):
        self.messages.clear()
        self.summary = ""
