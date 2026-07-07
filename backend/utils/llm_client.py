"""
LLM 客户端：统一封装 DeepSeek 调用
"""
from langchain_deepseek import ChatDeepSeek
from backend.config.settings import DEEPSEEK_API_KEY


def get_llm(temperature: float = 0.3):
    """获取 LLM 实例"""
    return ChatDeepSeek(
        model="deepseek-chat",
        api_key=DEEPSEEK_API_KEY,
        temperature=temperature,
    )


def get_llm_json_mode():
    """获取 JSON 模式 LLM（结构化输出用）"""
    return ChatDeepSeek(
        model="deepseek-chat",
        api_key=DEEPSEEK_API_KEY,
        temperature=0,
        model_kwargs={"response_format": {"type": "json_object"}},
    )
