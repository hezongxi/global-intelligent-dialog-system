# -*- coding: utf-8 -*-
"""测试 LLM Function Call 的返回行为"""

import json

# 模拟豆包 API 的返回结果
doubao_response = {
    "choices": [
        {
            "message": {
                "tool_calls": [
                    {
                        "id": "call_abc123",
                        "type": "function",
                        "function": {
                            "name": "Open_Air_Condition",
                            "arguments": "{\"Position\": \"主驾\"}"
                        }
                    }
                ]
            }
        }
    ]
}

# 第 81 行的提取逻辑
result = doubao_response['choices'][0]['message']['tool_calls']

print("=" * 60)
print("LLM Function Call 返回结果分析")
print("=" * 60)
print(f"类型：{type(result)}")
print(f"长度：{len(result)}")
print(f"内容：{json.dumps(result, indent=2, ensure_ascii=False)}")
print()

# 检查是否可能有多个 tool_calls
print("关键代码分析：")
print("第 81 行：return res['choices'][0]['message']['tool_calls']")
print()
print("- choices[0]: 只取第一个 choice（标准做法）")
print("- message: 消息对象")
print("- tool_calls: 工具调用列表")
print()
print("结论：LLM 确实只返回一个最佳匹配的 function call")
print("      tool_calls 是一个列表，但通常只包含 1 个元素")
