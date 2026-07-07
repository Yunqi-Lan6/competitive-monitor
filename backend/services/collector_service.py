"""
数据采集服务 — 成员A负责润色
从数据源爬取/拉取竞品信息
"""
import requests
from datetime import datetime
from backend.utils.database import insert_article, init_db


# ── 示例数据源（占位）──
MOCK_NEWS = [
    {"source": "竞品A-官网", "title": "竞品A发布V3.0版本，新增AI功能",
     "url": "https://example.com/news/1",
     "content": "竞品A今日宣布V3.0版本正式上线，新版本集成了大语言模型能力，支持智能搜索和个性化推荐。"},
    {"source": "竞品B-GitHub", "title": "竞品B开源核心模块",
     "url": "https://github.com/competitor-b/core",
     "content": "竞品B在GitHub上开源了其核心路由模块，采用Apache 2.0协议，首日获得500+ Star。"},
    {"source": "36氪", "title": "竞品C完成B轮融资5000万美元",
     "url": "https://36kr.com/p/12345",
     "content": "竞品C今日宣布完成5000万美元B轮融资，由红杉资本领投，资金将用于海外市场拓展和产品研发。"},
]


def fetch_from_source(source_name: str, source_url: str) -> list[dict]:
    """从单个数据源拉取数据（具体爬虫逻辑由成员A实现）"""
    # TODO: 成员A替换为真实爬虫/API调用
    return [item for item in MOCK_NEWS if source_name in item["source"]]


def collect_all_sources() -> list[dict]:
    """遍历所有数据源，采集数据并存入数据库"""
    init_db()
    all_articles = []
    for news in MOCK_NEWS:
        insert_article(
            source=news["source"],
            title=news["title"],
            url=news["url"],
            content=news["content"],
            published_at=datetime.now().isoformat()
        )
        all_articles.append(news)
    return all_articles


def search_news(keyword: str) -> list[dict]:
    """简单关键词搜索"""
    all_articles = collect_all_sources()
    return [a for a in all_articles if keyword in a["title"] or keyword in a["content"]]
