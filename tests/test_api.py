import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
import json

endpoint = "https://models.github.ai/inference"
model = "mistral-ai/mistral-medium-2505"
token = os.environ.get("GITHUB_TOKEN")
if not token:
    raise ValueError("环境变量 'GITHUB_TOKEN' 未设置。请设置该变量。")


client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

system_prompt = "你是一名测试工程师，以下是pytest的测试报告，请分析失败原因并总结整体测试情况："

user_prompt = r"""
platform win32 -- Python 3.11.7, pytest-7.4.0, pluggy-1.0.0 -- C:\Users\11602\anaconda3\python.exe
cachedir: .pytest_cache
Custom Test Report Header: Swap Function Tests!!!!!!!!!!!!!!!
rootdir: C:\Users\11602\Desktop\test_example
configfile: pytest.ini
plugins: anyio-4.2.0
collected 11 items

tests/test_swap.py::test_swap_normal PASSED                                                                                                                                                              [  9%]
tests/test_swap.py::test_swap_same_index_does_nothing PASSED                                                                                                                                             [ 18%]
tests/test_swap.py::test_swap_first_and_last PASSED                                                                                                                                                      [ 27%]
tests/test_swap.py::test_swap_with_duplicates PASSED                                                                                                                                                     [ 36%]
tests/test_swap.py::test_swap_none_raises_typeerror PASSED                                                                                                                                               [ 45%]
tests/test_swap.py::test_swap_index_out_of_range_raises_indexerror PASSED                                                                                                                                [ 54%]
tests/test_swap.py::test_invariant_sum_unchanged PASSED                                                                                                                                                  [ 63%]
tests/test_swap.py::test_param_swaps[0-0] PASSED                                                                                                                                                         [ 72%]
tests/test_swap.py::test_param_swaps[0-1] PASSED                                                                                                                                                         [ 81%]
tests/test_swap.py::test_param_swaps[1-0] PASSED                                                                                                                                                         [ 90%]
tests/test_swap.py::test_randomized_small_arrays PASSED 
"""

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

print(response.choices[0].message.content)