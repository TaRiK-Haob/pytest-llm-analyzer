import pytest
import json
from llm_api import analyze_report  # 你自己封装的LLM接口函数

def pytest_terminal_summary(terminalreporter, exitstatus):
    """在测试结束时自动调用"""
    summary = {
        "passed": len(terminalreporter.stats.get("passed", [])),
        "failed": len(terminalreporter.stats.get("failed", [])),
        "errors": len(terminalreporter.stats.get("error", [])),
        "duration": terminalreporter._session_duration,
    }

    # 收集详细失败信息
    details = []
    for report in terminalreporter.stats.get("failed", []):
        details.append({
            "nodeid": report.nodeid,
            "longrepr": str(report.longrepr)
        })
    summary["details"] = details

    print("\n=== 调用 LLM 进行分析中 ===")
    analysis = analyze_report(summary)
    print("\n=== LLM 分析结果 ===")
    print(analysis)
