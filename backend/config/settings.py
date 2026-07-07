"""
全局配置文件
"""
import os
from dotenv import load_dotenv

# 加载项目根目录下的 .env
load_dotenv()

# API 密钥
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY", "")
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING", "true")

# 数据库路径
DATABASE_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "monitor.db")

# 向量库路径
VECTOR_STORE_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "vector_store")

# 数据源配置（可扩展）
SOURCES = [
    {"name": "GitHub", "type": "api", "url": "https://api.github.com"},
    {"name": "官网新闻", "type": "scrape", "url": ""},  # 填入实际竞品官网
]
