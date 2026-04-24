"""
Benchmark package — scenarios, runner, and report generator.
"""

from benchmark.scenarios import SCENARIOS
from benchmark.runner import run_scenario, run_full_benchmark, evaluate_response
from benchmark.report import generate_benchmark_md

__all__ = [
    "SCENARIOS",
    "run_scenario",
    "run_full_benchmark",
    "evaluate_response",
    "generate_benchmark_md",
]
