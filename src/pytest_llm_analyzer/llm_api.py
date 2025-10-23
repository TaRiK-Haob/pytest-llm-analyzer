import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
import json

def init_client(model="mistral-ai/mistral-medium-2505"):
    endpoint = "https://models.github.ai/inference"
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("请设置环境变量 GITHUB_TOKEN，值为你的 GitHub 访问令牌。")

    client = ChatCompletionsClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(token),
    )
    return client

def analyze_report(report_summary):
    model = "mistral-ai/mistral-medium-2505"
    client = init_client(model=model)

    user_prompt = "report_summary"
    system_prompt = """你是一名经验丰富的测试工程师，负责分析pytest测试报告。你的任务包括：
    1. 生成报告摘要：包括通过率、失败数、平均执行时间等。
    2. 对失败用例进行语义分析：解释异常堆栈可能的原因，并结合源码上下文。
    3. 提供测试建议：如新测试用例建议（边界条件、异常输入）。
    4. 输出格式：使用编号列表或段落，确保清晰、简洁。
    请基于提供的测试数据给出分析。"""

    messages = [
            SystemMessage(system_prompt),
            UserMessage(user_prompt),
        ]

    response = client.complete(
        messages=messages,
        temperature=0.8,
        top_p=0.1,
        max_tokens=2048,
        model=model
    )

    # print(response.choices[0].message.content)
    return response.choices[0].message.content