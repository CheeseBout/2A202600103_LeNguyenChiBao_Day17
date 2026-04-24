"""
Benchmark entry point — run all 10 scenarios and generate BENCHMARK.md.
"""

import json
from pathlib import Path

from benchmark import run_full_benchmark, generate_benchmark_md


if __name__ == "__main__":
    print("=" * 60)
    print("  BENCHMARK: Multi-Memory Agent — Lab #17")
    print("=" * 60)

    results = run_full_benchmark()

    # Generate and save BENCHMARK.md
    md = generate_benchmark_md(results)
    out_path = Path(__file__).parent / "BENCHMARK.md"
    out_path.write_text(md, encoding="utf-8")
    print(f"\n{'='*60}")
    print(f"  Benchmark complete! Results saved to {out_path}")
    print(f"{'='*60}")

    # Also save raw JSON
    data_dir = Path(__file__).parent / "memory_data"
    data_dir.mkdir(exist_ok=True)
    raw_path = data_dir / "benchmark_results.json"
    raw_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2, default=str),
        encoding="utf-8",
    )
    print(f"  Raw results: {raw_path}")
