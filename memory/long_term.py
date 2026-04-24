"""
Long-term Memory — Redis-backed KV store (using fakeredis).

Data structures (theo slide):
  - Hash  : user preferences  (key = "profile:{uid}")
  - Set   : user facts        (key = "facts:{uid}")
  - List  : session history    (key = "sessions:{uid}")

TTL defaults:
  - preferences  90 days
  - facts        30 days
  - sessions      7 days
"""

import json

import fakeredis

from config.settings import trim_to_budget

# TTL constants (seconds)
TTL_PREFS    = 90 * 24 * 3600   # 90 days
TTL_FACTS    = 30 * 24 * 3600   # 30 days
TTL_SESSIONS =  7 * 24 * 3600   #  7 days


class LongTermMemory:
    """Persistent user profile stored in Redis (fakeredis in-memory).

    Uses three Redis data structures:
      • Hash  ``profile:<uid>``  — key-value preferences
      • Set   ``facts:<uid>``    — discrete fact strings
      • List  ``sessions:<uid>`` — recent session summaries
    All reads are O(1) / O(n-fields) — production-ready pattern.
    """

    def __init__(self, user_id: str = "default"):
        self.r = fakeredis.FakeRedis(decode_responses=True)
        self.uid = user_id
        self._pk = f"profile:{self.uid}"   # Hash
        self._fk = f"facts:{self.uid}"     # Set
        self._sk = f"sessions:{self.uid}"  # List

    # ------------------------------------------------------------------
    # Convenience property: merged view used by the rest of the agent
    # ------------------------------------------------------------------
    @property
    def profile(self) -> dict:
        """Return a merged dict of all profile hash fields."""
        return self.r.hgetall(self._pk)

    # ------------------------------------------------------------------
    # HASH — preferences (language, style, etc.)
    # ------------------------------------------------------------------

    def set_preference(self, key: str, value: str):
        self.r.hset(self._pk, key, value)
        self.r.expire(self._pk, TTL_PREFS)

    def get_preference(self, key: str) -> str | None:
        return self.r.hget(self._pk, key)

    # ------------------------------------------------------------------
    # SET — discrete facts ("biết Python", "học ML")
    # ------------------------------------------------------------------

    def add_fact(self, fact: str):
        self.r.sadd(self._fk, fact)
        self.r.expire(self._fk, TTL_FACTS)

    def get_facts(self) -> set[str]:
        return self.r.smembers(self._fk)

    def remove_fact(self, fact: str):
        self.r.srem(self._fk, fact)

    # ------------------------------------------------------------------
    # LIST — session summaries (recent first)
    # ------------------------------------------------------------------

    def push_session(self, summary: str):
        self.r.lpush(self._sk, summary)
        self.r.ltrim(self._sk, 0, 19)  # keep last 20
        self.r.expire(self._sk, TTL_SESSIONS)

    def get_sessions(self, n: int = 5) -> list[str]:
        return self.r.lrange(self._sk, 0, n - 1)

    # ------------------------------------------------------------------
    # UNIFIED update / save / context (backward-compatible interface)
    # ------------------------------------------------------------------

    def update_facts(self, facts: dict):
        """Update profile hash; recency wins on conflict."""
        for k, v in facts.items():
            old = self.r.hget(self._pk, k)
            if old is not None and old != str(v):
                print(f"  [Conflict] '{k}': '{old}' -> '{v}' (recency wins)")
            self.r.hset(self._pk, k, str(v))
        self.r.expire(self._pk, TTL_PREFS)

    def save(self):
        """No-op — Redis writes are immediate."""
        pass

    def get_context(self, budget_tokens: int) -> str:
        """Render all long-term memory sections into a text block."""
        sections: list[str] = []

        # 1. Profile hash
        profile = self.r.hgetall(self._pk)
        if profile:
            sections.append("[User Profile — Redis Hash]")
            for k, v in profile.items():
                sections.append(f"- {k}: {v}")

        # 2. Fact set
        facts = self.r.smembers(self._fk)
        if facts:
            sections.append("[User Facts — Redis Set]")
            for f in sorted(facts):
                sections.append(f"- {f}")

        # 3. Session history
        sessions = self.r.lrange(self._sk, 0, 4)
        if sessions:
            sections.append("[Recent Sessions — Redis List]")
            for i, s in enumerate(sessions):
                sections.append(f"- Session {i+1}: {s}")

        if not sections:
            return ""
        return trim_to_budget("\n".join(sections), budget_tokens)

    def delete_key(self, key: str):
        """Remove a single field from the profile hash."""
        self.r.hdel(self._pk, key)

    def clear(self):
        """Delete all memory for this user (Right to be Forgotten)."""
        self.r.delete(self._pk, self._fk, self._sk)
