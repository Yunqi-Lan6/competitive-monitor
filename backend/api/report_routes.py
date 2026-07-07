"""
报告相关 API 路由
"""
from fastapi import APIRouter
from backend.services.collector_service import collect_all_sources
from backend.services.analyzer_service import batch_analyze
from backend.services.report_service import generate_brief, generate_comparison_report
from backend.services.retriever_service import build_vector_store, search_similar

router = APIRouter(prefix="/api/report", tags=["报告"])


@router.get("/daily")
def daily_brief():
    """生成今日竞品日报"""
    articles = collect_all_sources()
    analyzed = batch_analyze(articles)
    brief = generate_brief(analyzed)
    return {"status": "ok", "brief": brief}


@router.get("/comparison")
def comparison():
    """竞品对标分析"""
    articles = collect_all_sources()
    analyzed = batch_analyze(articles)
    report = generate_comparison_report(analyzed)
    return {"status": "ok", "report": report}


@router.post("/vectorize")
def build_index():
    """构建向量索引"""
    articles = collect_all_sources()
    store = build_vector_store(articles)
    return {"status": "ok", "message": "向量库已构建"}


@router.get("/search")
def semantic_search(q: str = "", k: int = 5):
    """语义检索"""
    results = search_similar(q, k=k)
    return {"status": "ok", "query": q, "results": results}
