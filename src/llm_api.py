import openai

def analyze_report(summary):
    prompt = f"""
以下是pytest的测试报告，请分析失败原因并总结整体测试情况：
{json.dumps(summary, indent=2, ensure_ascii=False)}
请输出：
1. 测试覆盖的功能点推测；
2. 失败用例的可能原因；
3. 对应代码层面的优化建议；
4. 测试用例改进建议。
"""
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
    )
    return response["choices"][0]["message"]["content"]
