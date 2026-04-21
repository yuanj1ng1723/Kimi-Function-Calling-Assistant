# -*- coding: utf-8 -*-
"""
工具函数定义模块 - Anthropic / Kimi K2.5 Function Calling 格式
每个函数包含：name（函数名）、description（描述）、input_schema（参数定义）
"""

function_list = [
    {
        "type": "function",
        "name": "query_city_weather",
        "description": "查询指定城市的天气预报，包括温度、天气状况、风力等详细信息",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "要查询天气的城市名称，例如：北京、上海、广州"
                }
            },
            "required": ["city"]
        }
    },
    {
        "type": "function",
        "name": "send_email",
        "description": "发送电子邮件，可以指定收件人、邮件标题和正文内容",
        "input_schema": {
            "type": "object",
            "properties": {
                "to_email": {
                    "type": "string",
                    "description": "收件人的电子邮箱地址"
                },
                "title": {
                    "type": "string",
                    "description": "邮件的标题/主题"
                },
                "body": {
                    "type": "string",
                    "description": "邮件的正文内容"
                }
            },
            "required": ["to_email", "title", "body"]
        }
    },
    {
        "type": "function",
        "name": "addition_function",
        "description": "计算两个数值的加法运算结果",
        "input_schema": {
            "type": "object",
            "properties": {
                "left": {
                    "type": "number",
                    "description": "加号左侧的数值"
                },
                "right": {
                    "type": "number",
                    "description": "加号右侧的数值"
                }
            },
            "required": ["left", "right"]
        }
    },
    {
        "type": "function",
        "name": "substruction_function",
        "description": "计算两个数值的减法运算结果（左边的数值减去右边的数值）",
        "input_schema": {
            "type": "object",
            "properties": {
                "left": {
                    "type": "number",
                    "description": "减号左侧的数值（被减数）"
                },
                "right": {
                    "type": "number",
                    "description": "减号右侧的数值（减数）"
                }
            },
            "required": ["left", "right"]
        }
    },
    {
        "type": "function",
        "name": "multiplication_function",
        "description": "计算两个数值的乘法运算结果",
        "input_schema": {
            "type": "object",
            "properties": {
                "left": {
                    "type": "number",
                    "description": "乘号左侧的数值"
                },
                "right": {
                    "type": "number",
                    "description": "乘号右侧的数值"
                }
            },
            "required": ["left", "right"]
        }
    },
    {
        "type": "function",
        "name": "division_function",
        "description": "计算两个数值的除法运算结果（左边的数值除以右边的数值）",
        "input_schema": {
            "type": "object",
            "properties": {
                "left": {
                    "type": "number",
                    "description": "除号左侧的数值（被除数）"
                },
                "right": {
                    "type": "number",
                    "description": "除号右侧的数值（除数，不能为零）"
                }
            },
            "required": ["left", "right"]
        }
    }
]
