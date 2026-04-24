"""
Benchmark report generator — produces BENCHMARK.md content.
"""


def generate_benchmark_md(results: list[dict]) -> str:
    """Generate BENCHMARK.md content from benchmark results."""
    lines = []
    lines.append("# BENCHMARK.md — Lab #17: Multi-Memory Agent")
    lines.append("")
    lines.append("## Overview")
    lines.append("")
    lines.append("Benchmark so sánh agent **có memory** vs **không memory** trên 10 multi-turn conversations.")
    lines.append("Mỗi scenario test một khía cạnh khác nhau của memory system.")
    lines.append("")

    # Summary table
    lines.append("## Summary Table")
    lines.append("")
    lines.append("| # | Scenario | Category | No-Memory Result | With-Memory Result | Pass? |")
    lines.append("|---|----------|----------|------------------|---------------------|-------|")

    total_pass = 0
    total_wm_tokens = 0
    total_nm_tokens = 0

    for r in results:
        wm = r["with_memory"]
        nm = r["no_memory"]
        wm_pass = wm["evaluation"].get("passed", False)
        nm_resp = nm["check_response"][:60].replace("|", "/").replace("\n", " ")
        wm_resp = wm["check_response"][:60].replace("|", "/").replace("\n", " ")
        status = "✅ Pass" if wm_pass else "❌ Fail"
        if wm_pass:
            total_pass += 1
        total_wm_tokens += wm["total_tokens"]
        total_nm_tokens += nm["total_tokens"]

        lines.append(
            f"| {wm['id']} | {wm['name']} | {wm['category']} | "
            f"{nm_resp}... | {wm_resp}... | {status} |"
        )

    lines.append("")
    lines.append(f"**Pass rate: {total_pass}/{len(results)}**")
    lines.append("")

    # Detailed results
    lines.append("## Detailed Results")
    lines.append("")

    for r in results:
        wm = r["with_memory"]
        nm = r["no_memory"]
        lines.append(f"### Scenario {wm['id']}: {wm['name']}")
        lines.append(f"**Category:** {wm['category']}")
        lines.append("")

        lines.append("#### Turns:")
        lines.append("")
        for i, (wt, nt) in enumerate(zip(wm["turns"], nm["turns"])):
            lines.append(f"**Turn {i+1}:** `{wt['user']}`")
            lines.append(f"- With-memory response ({wt['tokens']} tokens): {wt['response'][:200]}")
            lines.append(f"- No-memory response ({nt['tokens']} tokens): {nt['response'][:200]}")
            lines.append("")

        ev = wm["evaluation"]
        lines.append(f"**Evaluation:** {'PASS ✅' if ev.get('passed') else 'FAIL ❌'}")
        if ev.get("found"):
            lines.append(f"- Found keywords: {ev['found']}")
        if ev.get("missing"):
            lines.append(f"- Missing keywords: {ev['missing']}")
        if ev.get("unexpected_found"):
            lines.append(f"- Unexpected keywords found: {ev['unexpected_found']}")
        lines.append("")
        lines.append("---")
        lines.append("")

    # Metrics
    lines.append("## Metrics Analysis")
    lines.append("")
    lines.append("### Token Efficiency")
    lines.append("")
    lines.append("| Metric | No-Memory | With-Memory |")
    lines.append("|--------|-----------|-------------|")
    lines.append(f"| Total tokens (response) | {total_nm_tokens} | {total_wm_tokens} |")
    lines.append(f"| Avg tokens/scenario | {total_nm_tokens // len(results)} | {total_wm_tokens // len(results)} |")
    lines.append("")

    # Memory hit rate
    lines.append("### Memory Hit Rate")
    lines.append("")
    cats = {}
    for r in results:
        cat = r["with_memory"]["category"]
        passed = r["with_memory"]["evaluation"].get("passed", False)
        cats.setdefault(cat, {"total": 0, "passed": 0})
        cats[cat]["total"] += 1
        if passed:
            cats[cat]["passed"] += 1

    lines.append("| Category | Scenarios | Passed | Hit Rate |")
    lines.append("|----------|-----------|--------|----------|")
    for cat, data in cats.items():
        rate = f"{data['passed']/data['total']*100:.0f}%"
        lines.append(f"| {cat} | {data['total']} | {data['passed']} | {rate} |")
    lines.append("")

    # Token budget breakdown
    lines.append("### Token Budget Breakdown")
    lines.append("")
    lines.append("- **Model:** gpt-4o-mini (128K context)")
    lines.append(f"- **Total memory budget:** {int(128000 * 0.20)} tokens (20% of context)")
    lines.append(f"- **Short-term allocation:** 10% = {int(128000 * 0.10)} tokens")
    lines.append(f"- **Long-term allocation:** 4% = {int(128000 * 0.04)} tokens")
    lines.append(f"- **Episodic allocation:** 3% = {int(128000 * 0.03)} tokens")
    lines.append(f"- **Semantic allocation:** 3% = {int(128000 * 0.03)} tokens")
    lines.append("")

    # Reflection
    lines.append("## Reflection — Privacy & Limitations")
    lines.append("")
    lines.append("### 1. Memory nào giúp agent nhất?")
    lines.append("")
    lines.append("**Long-term profile memory** là hữu ích nhất vì nó cho phép agent nhớ user preferences")
    lines.append("và thông tin cá nhân qua các sessions. Episodic memory cũng rất hữu ích khi user hỏi về")
    lines.append("trải nghiệm trước đó.")
    lines.append("")
    lines.append("### 2. Memory nào rủi ro nhất nếu retrieve sai?")
    lines.append("")
    lines.append("**Long-term profile memory** rủi ro nhất vì nếu lưu sai fact (ví dụ: dị ứng sai),")
    lines.append("agent sẽ liên tục đưa ra gợi ý nguy hiểm. Semantic memory cũng rủi ro nếu retrieve")
    lines.append("document không liên quan, gây hallucination.")
    lines.append("")
    lines.append("### 3. Privacy & GDPR Concerns")
    lines.append("")
    lines.append("- **PII Storage:** Profile memory lưu tên, tuổi, địa chỉ, dị ứng — đây là PII nhạy cảm.")
    lines.append("  Cần explicit consent trước khi lưu.")
    lines.append("- **Right to be Forgotten:** Hệ thống hiện tại hỗ trợ `delete_key()` và `clear()` cho mỗi")
    lines.append("  memory backend. Trong production cần propagate deletion đến tất cả copies.")
    lines.append("- **TTL:** Profile facts nên có TTL (ví dụ: preferences 90 ngày, session data 7 ngày)")
    lines.append("  để tự động cleanup dữ liệu cũ.")
    lines.append("- **Data Minimization:** Chỉ extract và lưu facts thực sự cần thiết, không lưu toàn bộ")
    lines.append("  conversation verbatim.")
    lines.append("- **Consent Management:** Cần mechanism để user opt-in/opt-out memory storage.")
    lines.append("")
    lines.append("### 4. Nếu user yêu cầu xóa memory")
    lines.append("")
    lines.append("Cần xóa ở **tất cả 4 backends:**")
    lines.append("- Short-term: clear buffer")
    lines.append("- Long-term: delete từ JSON/KV store")
    lines.append("- Episodic: remove episodes liên quan")
    lines.append("- Semantic: delete documents từ ChromaDB")
    lines.append("")
    lines.append("Trong multi-agent system, deletion request phải propagate đến tất cả agents có copy")
    lines.append("(Federated Forgetting).")
    lines.append("")
    lines.append("### 5. Limitations kỹ thuật")
    lines.append("")
    lines.append("1. **Keyword-based episodic search:** Hiện tại dùng keyword overlap thay vì")
    lines.append("   semantic similarity, miss nhiều trường hợp paraphrase.")
    lines.append("2. **LLM-based extraction unreliable:** JSON parsing từ LLM output có thể fail,")
    lines.append("   cần better error handling và validation schema.")
    lines.append("3. **No TTL implementation:** Facts không tự expire, có thể outdated.")
    lines.append("4. **Single-user design:** Không có user isolation, khó scale multi-tenant.")
    lines.append("5. **Cold start problem:** Semantic memory trống khi bắt đầu, cần seed data.")
    lines.append("6. **Context window waste:** Khi memory lớn, phần lớn budget dùng cho memory")
    lines.append("   context thay vì task-relevant information.")
    lines.append("")

    return "\n".join(lines)
