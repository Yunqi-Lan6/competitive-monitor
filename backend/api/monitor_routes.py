"""
监控相关 API 路由
"""
from fastapi import APIRouter
from backend.services.collector_service import collect_all_sources, search_news
from backend.services.analyzer_service import batch_analyze, compare_competitors

router = APIRouter(prefix="/api/monitor", tags=["监控"])


@router.post("/collect")
def collect_data():
    """触发数据采集"""
    articles = collect_all_sources()
    return {"status": "ok", "count": len(articles), "articles": articles}


@router.get("/analyze")
def analyze_data():
    """分析已采集的数据"""
    articles = collect_all_sources()
    results = batch_analyze(articles)
    return {"status": "ok", "count": len(results), "results": results}


@router.get("/compare")
def compare():
    """横向对比竞品"""
    articles = collect_all_sources()
    analyzed = batch_analyze(articles)
    report = compare_competitors(analyzed)
    return {"status": "ok", "report": report}


@router.get("/search")
def search(q: str = ""):
    """关键词搜索"""
    results = search_news(q)
    return {"status": "ok", "query": q, "count": len(results), "results": results}
