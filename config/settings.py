"""
Configuration constants and helper utilities.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

import tiktoken
from openai import OpenAI

# ============================================================
# MODEL & TOKEN BUDGET
# ============================================================

MODEL = "gpt-4o-mini"
MAX_CONTEXT_TOKENS = 128_000
MEMORY_BUDGET_PCT = 0.20  # 20 % of context for all memory
TOKEN_BUDGET = int(MAX_CONTEXT_TOKENS * MEMORY_BUDGET_PCT)

SHORT_TERM_PCT = 0.10
LONG_TERM_PCT  = 0.04
EPISODIC_PCT   = 0.03
SEMANTIC_PCT   = 0.03

# ============================================================
# DATA PATHS
# ============================================================

DATA_DIR = Path(__file__).resolve().parent.parent / "memory_data"
DATA_DIR.mkdir(exist_ok=True)

EPISODIC_PATH = DATA_DIR / "episodic_log.json"
CHROMA_DIR    = str(DATA_DIR / "chroma_db")

# ============================================================
# SHARED CLIENTS
# ============================================================

enc = tiktoken.encoding_for_model(MODEL)
client = OpenAI()

# ============================================================
# HELPER FUNCTIONS
# ============================================================


def count_tokens(text: str) -> int:
    """Count the number of tokens in a text string."""
    return len(enc.encode(text))


def trim_to_budget(text: str, max_tokens: int) -> str:
    """Trim text to fit within a token budget."""
    tokens = enc.encode(text)
    if len(tokens) <= max_tokens:
        return text
    return enc.decode(tokens[:max_tokens]) + "\n... [trimmed]"


def budget_for(pct: float) -> int:
    """Calculate token budget for a given percentage of context window."""
    return int(MAX_CONTEXT_TOKENS * pct)
