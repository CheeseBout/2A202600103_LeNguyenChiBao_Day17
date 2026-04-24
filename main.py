"""
Lab #17 — Multi-Memory Agent with LangGraph
=============================================
Entry point: interactive chat mode.
"""

import json

from agent import chat_with_memory, reset_all_memory, long_term, episodic


if __name__ == "__main__":
    print("=" * 60)
    print("  Multi-Memory Agent with LangGraph — Lab #17")
    print("=" * 60)
    print("Commands:  /reset  /profile  /episodes  /quit")
    print("-" * 60)

    while True:
        user = input("\nYou: ").strip()
        if not user:
            continue
        if user == "/quit":
            break
        if user == "/reset":
            reset_all_memory()
            print("All memory cleared.")
            continue
        if user == "/profile":
            print(f"Profile: {json.dumps(long_term.profile, ensure_ascii=False, indent=2)}")
            continue
        if user == "/episodes":
            for ep in episodic.episodes[-5:]:
                print(f"  [{ep['timestamp'][:10]}] {ep['task'][:60]}")
            continue

        response = chat_with_memory(user)
        print(f"\nAgent: {response}")
