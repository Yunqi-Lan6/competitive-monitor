"""
智能分析服务 — 成员B负责润色
情感分析 + 关键词提取 + 实体识别
"""
import json
from backend.utils.llm_client import get_llm_json_mode

SENTIMENT_PROMPT = """你是一个专业的舆情分析师。请对以下文本进行情感分析，输出JSON格式：
{
    "sentiment": "positive/negative/neutral",
    "confidence": 0.0~1.0,
    "keywords": ["关键词1", "关键词2"],
    "entities": [{"name": "实体名", "type": "公司/产品/人物/技术"}],
    "summary": "一句话总结"
}

文本内容："""


def analyze_sentiment(text: str) -> dict:
    """对单段文本做情感分析和信息提取"""
    llm = get_llm_json_mode()
    response = llm.invoke(SENTIMENT_PROMPT + text)
    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        return {
            "sentiment": "neutral",
            "confidence": 0.5,
            "keywords": [],
            "entities": [],
            "summary": response.content[:200]
        }


def batch_analyze(articles: list[dict]) -> list[dict]:
    """批量分析多篇文章"""
    results = []
    for article in articles:
        analysis = analyze_sentiment(article.get("content", ""))
        results.append({
            **article,
            "sentiment": analysis.get("sentiment"),
            "confidence": analysis.get("confidence"),
            "keywords": analysis.get("keywords", []),
            "entities": analysis.get("entities", []),
            "summary": analysis.get("summary", ""),
        })
    return results


def compare_competitors(articles: list[dict]) -> str:
    """横向对比多个竞品"""
    if not articles:
        return "暂无数据"
    llm = get_llm_json_mode()
    sources = "\n".join([f"- [{a.get('source','')}] {a.get('summary','')}" for a in articles])
    response = llm.invoke(
        f"请对以下竞品动态做横向对比分析，输出关键差异点和各自优劣势：\n{sources}"
    )
    return response.content
