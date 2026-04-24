"""
Episodic Memory — JSON log of past episodes.
"""

import json, time, datetime, hashlib
from pathlib import Path

from config.settings import EPISODIC_PATH, trim_to_budget


class EpisodicMemory:
    """Append-only log of (task, trajectory, outcome, reflection)."""

    def __init__(self, path: Path = EPISODIC_PATH):
        self.path = path
        self.episodes: list[dict] = self._load()

    def _load(self) -> list[dict]:
        if self.path.exists():
            return json.loads(self.path.read_text(encoding="utf-8"))
        return []

    def save(self):
        self.path.write_text(
            json.dumps(self.episodes, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def add_episode(self, task: str, trajectory: str, outcome: str, reflection: str):
        self.episodes.append({
            "id": hashlib.md5(f"{task}{time.time()}".encode()).hexdigest()[:8],
            "timestamp": datetime.datetime.now().isoformat(),
            "task": task,
            "trajectory": trajectory,
            "outcome": outcome,
            "reflection": reflection,
        })
        self.save()

    def find_similar(self, query: str, k: int = 3) -> list[dict]:
        """Simple keyword overlap similarity."""
        query_words = set(query.lower().split())
        scored = []
        for ep in self.episodes:
            ep_text = f"{ep['task']} {ep['outcome']} {ep['reflection']}".lower()
            ep_words = set(ep_text.split())
            overlap = len(query_words & ep_words)
            if overlap > 0:
                scored.append((overlap, ep))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [ep for _, ep in scored[:k]]

    def get_context(self, query: str, budget_tokens: int) -> str:
        similar = self.find_similar(query, k=3)
        if not similar:
            return ""
        lines = []
        for ep in similar:
            lines.append(
                f"- Task: {ep['task']} | Outcome: {ep['outcome']} | "
                f"Reflection: {ep['reflection']}"
            )
        return trim_to_budget("[Episodic Memory]\n" + "\n".join(lines), budget_tokens)

    def clear(self):
        self.episodes.clear()
        self.save()
