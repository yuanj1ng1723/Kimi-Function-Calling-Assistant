# Kimi Function Calling 智能助手

基于 Kimi (Moonshot) API + OpenAI SDK 实现的 Function Calling 对话助手，参考 [openai-function-calling-use-examples](https://github.com/Simoon-F/openai-function-calling-use-examples)。

## 功能特性

- 🤖 **Kimi 大模型** - 使用 Kimi API 作为后端，支持 Function Calling
- 🌤️ **天气查询** - 调用高德地图 API 查询真实天气预报
- ✉️ **邮件发送** - 模拟发送邮件（可扩展为真实 SMTP 发送）
- ➕➖✖️➗ **计算器** - 加减乘除四则运算
- 💬 **对话历史** - 支持多轮对话，保留上下文
- ⚙️ **模型切换** - 侧边栏自由选择 Kimi 模型

## 项目结构

```
openai-function-calling/
├── main.py           # Streamlit 主程序
├── function.py       # 工具函数定义（OpenAI Function Calling 格式）
├── requirements.txt  # 依赖列表
├── .env              # 环境变量配置（填入你的 API Key）
└── README.md
```

## 安装与运行

### 1. 安装依赖

```bash
cd openai-function-calling
pip install -r requirements.txt
```

### 2. 配置 API Key

在 `.env` 文件中填入你的 Kimi API Key：

```env
KIMI_API_KEY=sk-kimi-你的API密钥
KIMI_BASE_URL=https://api.moonshot.cn/v1
KIMI_MODEL=moonshot-v1-32k
```

> 💡 如果你没有高德地图 API Key，天气查询功能会返回提示信息（不影响其他功能）。

### 3. 启动应用

```bash
streamlit run main.py
```

浏览器会自动打开 http://localhost:8501

## 快速测试（命令行版本）

如果你只想快速测试 Function Calling，不使用 Web 界面，可以运行：

```python
import os
from openai import OpenAI
import json
import function as f

client = OpenAI(
    api_key="sk-kimi-你的API密钥",
    base_url="https://api.moonshot.cn/v1",
)

messages = [{"role": "user", "content": "帮我查一下北京的天气"}]

response = client.chat.completions.create(
    model="moonshot-v1-32k",
    messages=messages,
    tools=f.function_list,
    tool_choice="auto",
)

msg = response.choices[0].message
print(f"函数调用: {msg.tool_calls}")
print(f"内容回复: {msg.content}")
```

## 核心原理

Function Calling 的工作流程：

```
用户提问
    │
    ▼
┌─────────────────────┐
│  模型判断是否需要    │
│  调用工具函数        │
└─────────────────────┘
    │
    ├── 是 → 返回 tool_calls（函数名+参数）
    │         │
    │         ▼
    │    执行本地函数
    │         │
    │         ▼
    │    将结果发回模型
    │         │
    │         ▼
    │    模型生成最终回复
    │
    └── 否 → 直接返回文字回复
```

## 扩展工具函数

在 `function.py` 中添加新工具：

```python
{
    "name": "your_function_name",
    "description": "函数功能描述",
    "parameters": {
        "type": "object",
        "properties": {
            "param1": {"type": "string", "description": "参数描述"}
        },
        "required": ["param1"]
    }
}
```

然后在 `main.py` 的 `IntentsList` 类中实现对应的方法即可。

## 依赖说明

| 包名 | 用途 |
|------|------|
| openai | OpenAI SDK，连接 Kimi API |
| streamlit | Web 界面框架 |
| streamlit-chat | 对话气泡组件 |
| python-dotenv | 读取 .env 环境变量 |
| requests | 天气 API HTTP 请求 |

## 注意事项

- Kimi API Key 以 `sk-kimi-` 开头，通过 OpenAI SDK + `base_url` 配置使用
- 高德地图 API Key 为可选项，不影响核心功能
- 建议使用 `moonshot-v1-32k` 模型，支持 32k 上下文窗口

 
 效果图展示
 <img width="2559" height="1368" alt="b914443292118474fb0c5bf711b3a233" src="https://github.com/user-attachments/assets/3dc34478-45ed-4367-b006-18e395eeb861" />

