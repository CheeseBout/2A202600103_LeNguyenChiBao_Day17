"""
Benchmark runner — execute scenarios and collect results.
"""

import time

from config.settings import count_tokens
from agent import (
    chat_with_memory, chat_without_memory, reset_all_memory, semantic,
)
from benchmark.scenarios import SCENARIOS


def evaluate_response(
    response: str,
    expected: list[str],
    unexpected: list[str] | None = None,
) -> dict:
    """Check if response contains expected keywords and not unexpected ones."""
    response_lower = response.lower()
    found = [kw for kw in expected if kw.lower() in response_lower]
    missing = [kw for kw in expected if kw.lower() not in response_lower]

    has_unexpected = []
    if unexpected:
        has_unexpected = [kw for kw in unexpected if kw.lower() in response_lower]

    passed = len(found) == len(expected) and len(has_unexpected) == 0
    return {
        "passed": passed,
        "found": found,
        "missing": missing,
        "unexpected_found": has_unexpected,
        "token_count": count_tokens(response),
    }


def run_scenario(scenario: dict, use_memory: bool) -> dict:
    """Run a single multi-turn scenario."""
    results = {
        "id": scenario["id"],
        "name": scenario["name"],
        "category": scenario["category"],
        "mode": "with-memory" if use_memory else "no-memory",
        "turns": [],
        "check_response": "",
        "evaluation": {},
        "total_tokens": 0,
        "latency_ms": 0,
    }

    # Setup semantic knowledge if needed
    if use_memory and "setup_knowledge" in scenario:
        for doc_id, text in scenario["setup_knowledge"]:
            semantic.add_knowledge(doc_id, text, {"source": "faq"})

    check_idx = scenario["check_turn"]

    for i, turn in enumerate(scenario["turns"]):
        start = time.time()
        if use_memory:
            response = chat_with_memory(turn)
        else:
            response = chat_without_memory(turn)
        elapsed = (time.time() - start) * 1000

        turn_data = {
            "user": turn[:80],
            "response": response[:300],
            "tokens": count_tokens(response),
            "latency_ms": round(elapsed),
        }
        results["turns"].append(turn_data)
        results["total_tokens"] += turn_data["tokens"]
        results["latency_ms"] += turn_data["latency_ms"]

        if i == check_idx:
            results["check_response"] = response
            results["evaluation"] = evaluate_response(
                response,
                scenario.get("expected_keywords", []),
                scenario.get("unexpected_keywords"),
            )

    return results


def run_full_benchmark() -> list[dict]:
    """Run all 10 scenarios for both modes."""
    all_results = []

    for scenario in SCENARIOS:
        print(f"\n{'='*60}")
        print(f"Scenario {scenario['id']}: {scenario['name']}")
        print(f"Category: {scenario['category']}")
        print(f"{'='*60}")

        # --- With memory ---
        reset_all_memory()
        print("  Running WITH memory...")
        wm = run_scenario(scenario, use_memory=True)
        print(f"    Check: {'PASS' if wm['evaluation'].get('passed') else 'FAIL'}")

        # --- Without memory ---
        print("  Running WITHOUT memory...")
        nm = run_scenario(scenario, use_memory=False)
        print(f"    Check: {'PASS' if nm['evaluation'].get('passed') else 'FAIL'}")

        all_results.append({"with_memory": wm, "no_memory": nm})

    return all_results
