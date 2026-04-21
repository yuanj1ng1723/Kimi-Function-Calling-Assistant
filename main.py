# -*- coding: utf-8 -*-
"""
Kimi Function Calling 智能助手 - Kimi K2.5 / Anthropic API 版本
适配 sk-kimi- 格式的 API Key，使用 Anthropic SDK 调用方式
"""

import time
import json
import os
import streamlit as st
import requests as rq
import anthropic
from dotenv import dotenv_values

# ── 初始化 Streamlit 页面 ──────────────────────────────────────────────
st.set_page_config(
    page_title="Kimi Function Calling 助手",
    page_icon="🤖",
    layout="centered",
)

# ── 加载 .env 环境变量 ────────────────────────────────────────────────
env = dotenv_values()

# ── 初始化 Anthropic 客户端（指向 Kimi 编程专用 API） ─────────────────
# Kimi 编程专用地址：https://api.kimi.com/coding
# 注意：sk-kimi- 开头的 Key 可以直接用于 Anthropic SDK + Kimi base_url
KIMI_API_KEY = os.getenv("KIMI_API_KEY") or env.get("KIMI_API_KEY", "")
KIMI_BASE_URL = os.getenv("KIMI_BASE_URL") or env.get("KIMI_BASE_URL", "https://api.kimi.com/coding")
DEFAULT_MODEL = os.getenv("KIMI_MODEL") or env.get("KIMI_MODEL", "kimi-k2.5")

client = anthropic.Anthropic(
    api_key=KIMI_API_KEY,
    base_url=KIMI_BASE_URL,
)

# ── 导入工具函数定义 ───────────────────────────────────────────────────
import function as f

# ── Streamlit 会话状态初始化 ──────────────────────────────────────────
if 'generated' not in st.session_state:
    st.session_state['generated'] = []
if 'past' not in st.session_state:
    st.session_state['past'] = []
if 'messages' not in st.session_state:
    st.session_state['messages'] = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "你是 Kimi，由月之暗面公司开发的智能助手。你功能强大，可以帮助用户完成各种任务。\n"
                        "当用户询问天气时，请调用 query_city_weather 工具查询真实天气数据。\n"
                        "当用户需要发送邮件时，请调用 send_email 工具。\n"
                        "当用户需要进行数学计算（加减乘除）时，请调用对应的计算工具。\n"
                        "请用友好、简洁的方式回复用户。"
                    )
                }
            ]
        }
    ]


# ─────────────────────────────────────────────────────────────────────
#  工具函数实现（对应 function.py 中定义的每个函数）
# ─────────────────────────────────────────────────────────────────────

class IntentsList:
    """工具函数实现类"""

    # 高德地图天气 API（免费注册：https://lbs.amap.com/）
    # 如无高德 API Key，query_city_weather 会返回模拟数据
    WEATHER_API_URL = "https://restapi.amap.com/v3/weather/weatherInfo"
    AMAP_API_KEY = os.getenv("AMAP_API_KEY") or env.get("AMAP_API_KEY", "")

    def query_city_weather(self, city: str) -> str:
        """
        查询城市的天气预报（使用高德地图 Weather API）
        无 API Key 时返回说明文字
        """
        if not self.AMAP_API_KEY:
            return (
                f"【提示】当前未配置高德地图 API Key，无法查询真实天气数据。\n"
                f"如需启用天气查询功能，请：\n"
                f"1. 访问 https://lbs.amap.com/ 注册高德开发者账号\n"
                f"2. 在控制台创建应用，获取 Web API Key\n"
                f"3. 在 .env 文件中添加 AMAP_API_KEY=你的Key\n"
                f"当前查询城市：{city}"
            )

        params = {
            "key": self.AMAP_API_KEY,
            "city": city,
            "output": "json",
            "extensions": "all",
        }

        try:
            response = rq.get(self.WEATHER_API_URL, params=params, timeout=10)
            response.raise_for_status()
            weather_data = response.json()

            if weather_data.get("status") == "0":
                return f"未找到城市「{city}」的天气信息，请检查城市名是否正确。"

            result_lines = []
            for item in weather_data.get("forecasts", []):
                location = item.get("province", "") + item.get("city", "")
                result_lines.append(f"📍 {location} 天气预报：")
                for cast in item.get("casts", []):
                    result_lines.append(
                        f"   📅 {cast.get('date')}  | "
                        f"白天：{cast.get('dayweather', 'N/A')} {cast.get('daytemp', 'N/A')}°C  | "
                        f"夜间：{cast.get('nightweather', 'N/A')} {cast.get('nighttemp', 'N/A')}°C  | "
                        f"风力：{cast.get('daypower', 'N/A')}级"
                    )
            return "\n".join(result_lines) if result_lines else "未获取到天气数据。"

        except Exception as e:
            return f"查询天气时出错：{e}"

    @staticmethod
    def send_email(to_email: str, title: str, body: str) -> str:
        """
        模拟发送邮件（实际发邮件需要配置 SMTP 或调用邮件服务 API）
        """
        # 这里仅返回确认信息，实际项目中可接入 SendGrid / Mailgun / SMTP 等
        return (
            f"✅ 邮件已「发送」（模拟）\n"
            f"   收件人：{to_email}\n"
            f"   标题：{title}\n"
            f"   正文：{body}"
        )

    @staticmethod
    def addition_function(left: float, right: float) -> float:
        """加法"""
        return left + right

    @staticmethod
    def substruction_function(left: float, right: float) -> float:
        """减法"""
        return left - right

    @staticmethod
    def multiplication_function(left: float, right: float) -> float:
        """乘法"""
        return left * right

    @staticmethod
    def division_function(left: float, right: float) -> str:
        """除法"""
        if right == 0:
            return "错误：除数不能为零！"
        return left / right


# ─────────────────────────────────────────────────────────────────────
#  核心调用函数：与大模型交互，处理 Function Calling
# ─────────────────────────────────────────────────────────────────────

def call_model(user_input: str, model: str = DEFAULT_MODEL):
    """
    发送用户消息给模型，返回模型响应。
    处理 Function Calling 流程：调用函数 → 将结果发回 → 获取最终回复
    Anthropic API 使用 /v1/messages 接口，消息格式为 role/content 结构
    """
    # 1. 将用户输入追加到消息历史（Anthropic 格式：role + content list）
    st.session_state['messages'].append(
        {
            "role": "user",
            "content": [{"type": "text", "text": user_input}]
        }
    )

    # 2. 首次请求：让模型决定是否调用工具
    with st.spinner("🤔 Kimi 正在思考..."):
        response = client.messages.create(
            model=model,
            messages=st.session_state['messages'],
            tools=f.function_list,
            tool_choice={"type": "auto"},
            max_tokens=4096,
        )

    assistant_output = response.content
    print(f"[DEBUG] 首次响应: {assistant_output}")

    # 3. 检查是否触发了工具调用
    tool_calls = [block for block in assistant_output if block.type == "tool_use"]

    if tool_calls:
        # 4. 执行被调用的工具函数
        intents_obj = IntentsList()

        # 追加 assistant 的 tool_use 消息到历史
        st.session_state['messages'].append({
            "role": "assistant",
            "content": assistant_output
        })

        for tool_call in tool_calls:
            method_name = tool_call.name
            raw_args = tool_call.input

            print(f"[DEBUG] 调用工具: {method_name}，参数: {raw_args}")

            # 通过反射调用对应的方法
            method = getattr(intents_obj, method_name, None)
            if method:
                try:
                    method_result = method(**raw_args)
                except Exception as e:
                    method_result = f"执行出错：{e}"
            else:
                method_result = f"未找到工具函数：{method_name}"

            # 5. 将工具执行结果追加到消息历史
            st.session_state['messages'].append({
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": tool_call.id,
                        "content": str(method_result),
                    }
                ]
            })

        # 6. 第二次请求：将工具结果发给模型，获取最终回复
        with st.spinner("🔧 工具执行完毕，Kimi 正在整理结果..."):
            second_response = client.messages.create(
                model=model,
                messages=st.session_state['messages'],
                tools=f.function_list,
                tool_choice={"type": "auto"},
                max_tokens=4096,
            )

        final_content = second_response.content
        final_text_blocks = [b.text for b in final_content if b.type == "text"]
        final_text = "\n".join(final_text_blocks) if final_text_blocks else ""

        st.session_state['messages'].append({
            "role": "assistant",
            "content": final_content
        })
        return final_text

    else:
        # 无工具调用，直接返回回复
        text_blocks = [b.text for b in assistant_output if b.type == "text"]
        content = "\n".join(text_blocks) if text_blocks else ""
        st.session_state['messages'].append({
            "role": "assistant",
            "content": assistant_output
        })
        return content


# ─────────────────────────────────────────────────────────────────────
#  Streamlit 界面渲染
# ─────────────────────────────────────────────────────────────────────

st.title("🤖 Kimi Function Calling 智能助手")

# 侧边栏配置
with st.sidebar:
    st.header("⚙️ 配置")
    st.session_state['model'] = st.selectbox(
        "选择模型",
        options=[
            "kimi-k2.5",
            "moonshot-v1-32k",
            "moonshot-v1-8k",
            "moonshot-v1-16k",
        ],
        index=0,
        help="推荐使用 kimi-k2.5（编程专用模型）"
    )

    st.divider()
    st.markdown("**📌 可用工具**")
    st.markdown("""
    - 🌤️ **天气查询** - 查询任意城市天气
    - ✉️ **发送邮件** - 模拟发送邮件
    - ➕➖✖️➗ **计算器** - 加减乘除运算
    """)
    st.divider()
    st.caption("Powered by Kimi K2.5 + Anthropic SDK")

# 检查 API Key
if not KIMI_API_KEY:
    st.error(
        "⚠️ 未检测到 `KIMI_API_KEY`！\n\n"
        "请在项目根目录创建 `.env` 文件，内容如下：\n\n"
        "```\nKIMI_API_KEY=sk-kimi-你的Key\n```"
    )
    st.stop()

# 清空对话按钮
if st.button("🗑️ 清空对话历史"):
    st.session_state['generated'] = []
    st.session_state['past'] = []
    st.session_state['messages'] = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "你是 Kimi，由月之暗面公司开发的智能助手。你功能强大，可以帮助用户完成各种任务。\n"
                        "当用户询问天气时，请调用 query_city_weather 工具查询真实天气数据。\n"
                        "当用户需要发送邮件时，请调用 send_email 工具。\n"
                        "当用户需要进行数学计算（加减乘除）时，请调用对应的计算工具。\n"
                        "请用友好、简洁的方式回复用户。"
                    )
                }
            ]
        }
    ]
    st.rerun()

# 用户输入
user_input = st.chat_input("输入你的问题，比如：帮我查一下北京的天气，或者计算 123+456")

if user_input:
    st.chat_message("user").write(user_input)
    st.session_state['past'].append(user_input)

    with st.chat_message("assistant"):
        with st.spinner(""):
            try:
                assistant_output = call_model(user_input, st.session_state.get('model', DEFAULT_MODEL))
                st.session_state['generated'].append(assistant_output or "（无回复）")
            except Exception as e:
                error_msg = f"❌ 请求出错：{e}"
                st.error(error_msg)
                st.session_state['generated'].append(error_msg)

# 渲染对话历史
response_container = st.container()
with response_container:
    for i in range(len(st.session_state.get('generated', []))):
        try:
            from streamlit_chat import message as stc_message
            stc_message(st.session_state['past'][i], is_user=True, key=f"{i}_user")
            stc_message(st.session_state['generated'][i], key=f"{i}_bot")
        except ImportError:
            # 如果 streamlit-chat 未安装，使用原生方式渲染
            with st.chat_message("user"):
                st.markdown(st.session_state['past'][i])
            with st.chat_message("assistant"):
                st.markdown(st.session_state['generated'][i])
