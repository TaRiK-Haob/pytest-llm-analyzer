import pytest
import json
from llm_api import analyze_report  # 你自己封装的LLM接口函数
import time
import statistics
import threading

# 启动是加载过往历史报告以及变更摘要
def pytest_sessionstart(session):
    """在测试会话开始时自动调用"""
    print("=== 测试会话开始 ===")
    # 记录会话开始时间
    session.start_time = time.time()

def pytest_terminal_summary(terminalreporter, exitstatus):
    """在测试结束时自动调用"""

    # 计算会话持续时间
    duration = time.time() - terminalreporter._sessionstarttime if hasattr(terminalreporter, '_sessionstarttime') else 0
    
    summary = {
        "passed": len(terminalreporter.stats.get("passed", [])),
        "failed": len(terminalreporter.stats.get("failed", [])),
        "errors": len(terminalreporter.stats.get("error", [])),
        "duration": duration,
    }

    # 收集详细失败信息
    details = []
    for report in terminalreporter.stats.get("failed", []):
        details.append({
            "nodeid": report.nodeid,
            "longrepr": str(report.longrepr)
        })
    summary["details"] = details

    with open("test_report_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4)

    print("\n=== 调用 LLM 进行分析中 ===")
    analysis = analyze_report(summary)
    print("\n=== LLM 分析结果 ===")
    with open("test_report_analysis.md", "w", encoding="utf-8") as f:
        f.write(analysis)