# -*- coding: utf-8 -*-
"""测试 slot_process 的实际运行结果"""

import json


def value_process(key, value):
    position_map = {
        "主驾": "MAIN",
        "副驾": "VICE",
        "左侧": "LEFT",
        "右侧": "RIGHT",
        "前排": "FRONT",
        "后排": "REAR",
        "左后": "LEFT_REAR",
        "右后": "RIGHT_REAR",
        "主对角": "MAIN_DIAGONAL",
        "副对角": "VICE_DIAGONAL",
        "所有": "ALL",
        "吹脚": "FOOT",
        "吹脸": "FACE",
        "吹窗": "WINDOW",
        "吹脸吹脚": "FACE_AND_FOOT",
        "吹窗吹脚": "WINDOW_AND_FOOT",
        "左前": "MAIN",
        "右前": "VICE",
        "主副驾": "FRONT"
    }
    if key in ["NUMBER", "RATIO"]:
        if '%' in value:
            value = float(eval(value.replace('%', '')) / 100)
        else:
            value = float(eval(value))
    elif key in ["POSITION"]:
        value = position_map.get(value, value)
    elif key == "对话时长":
        value = value.replace("秒", "")
    elif key == "Extreme":
        if value in ["最大", "最高", "最强", "最亮", "最热"]:
            value = "最大"
        if value in ["最小", "最低", "最弱", "最暗", "最冷"]:
            value = "最小"
    return value


def intent_slot(function, map_intent, slot_map):
    try:
        predict_e = function[0].get("function", {}).get("name", "NULL")
        predict_z = map_intent.get(predict_e, predict_e)
        slots_predict = function[0].get("function", {}).get("arguments", "{}")
        slots_predict = json.loads(slots_predict)
        
        result = predict_z + "-"
        slot_lst = []
        dict_slot = slot_map.get(predict_e)
        
        if slots_predict:
            for key, value in slots_predict.items():
                if value and isinstance(dict_slot, dict) and value != "不限":
                    key = dict_slot.get(key, key)
                    value = value_process(key, value)
                    slot_lst.append({key: value})
                    result = result + f"{key}:{str(value)}" + ","
                else:
                    continue
            result = result.rsplit(",", 1)[0]
        if ":" not in result:
            result = result + "无"
    except Exception as e:
        return "未知 - 无"

    return result


# ========== 测试用例 1：打开主驾空调 ==========
print("=" * 60)
print("测试用例 1：打开主驾空调")
print("=" * 60)

function1 = [
    {
        "function": {
            "name": "Open_Air_Condition",
            "arguments": '{"Position": "主驾"}'
        }
    }
]

map_intent1 = {
    "Open_Air_Condition": "打开空调",
}

slot_map1 = {
    "Open_Air_Condition": {"Position": "位置"},
}

result1 = intent_slot(function1, map_intent1, slot_map1)
print(f"输入：function=[{{'name': 'Open_Air_Condition', 'arguments': '{{\"Position\": \"主驾\"}}'}}]")
print(f"输出：{result1}")
print(f"预期：打开空调 - 位置：主驾（因为 key='位置'不匹配'POSITION'，所以保持原值）")
print()

# ========== 测试用例 2：设置温度到 25 度 ==========
print("=" * 60)
print("测试用例 2：把主驾温度调到 25 度")
print("=" * 60)

function2 = [
    {
        "function": {
            "name": "Set_Air_Condition_Temperature",
            "arguments": '{"Position": "主驾", "Number": "25", "Ratio": "", "Extreme": ""}'
        }
    }
]

map_intent2 = {
    "Set_Air_Condition_Temperature": "设置空调温度",
}

slot_map2 = {
    "Set_Air_Condition_Temperature": {
        "Position": "位置",
        "Number": "number",
        "Ratio": "ratio",
        "Extreme": "Extreme"
    },
}

result2 = intent_slot(function2, map_intent2, slot_map2)
print(f"输入：function=[{{'name': 'Set_Air_Condition_Temperature', ...}}]")
print(f"输出：{result2}")
print(f"注意：Number 会被转换为 number 类型，并转为 float")
print()

# ========== 测试用例 3：无参数情况 ==========
print("=" * 60)
print("测试用例 3：关闭空调")
print("=" * 60)

function3 = [
    {
        "function": {
            "name": "Close_Air_Condition",
            "arguments": "{}"
        }
    }
]

map_intent3 = {
    "Close_Air_Condition": "关闭空调",
}

slot_map3 = {
    "Close_Air_Condition": {"Position": "位置"},  # 虽然有定义，但 arguments 为空
}

result3 = intent_slot(function3, map_intent3, slot_map3)
print(f"输入：function=[{{'name': 'Close_Air_Condition', 'arguments': '{{}}'}}]")
print(f"输出：{result3}")
print(f"预期：关闭空调 - 无")
