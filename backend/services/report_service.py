"""
报告生成服务 — 由检索和分析结果合成为简报
"""
from backend.utils.llm_client import get_llm


def generate_brief(analyses: list[dict]) -> str:
    """基于分析结果生成竞品情报简报"""
    if not analyses:
        return "暂无分析数据，请先运行数据采集与分析。"

    llm = get_llm(temperature=0.5)

    # 构建分析摘要
    summary_lines = []
    for a in analyses:
        summary_lines.append(
            f"- [{a.get('source','')}] {a.get('title','')}\n"
            f"  情感: {a.get('sentiment','?')} | "
            f"关键词: {', '.join(a.get('keywords',[]))}\n"
            f"  摘要: {a.get('summary','')}"
        )

    prompt = (
        "你是竞品情报分析师。请根据以下信息生成一份Markdown格式的竞品日报：\n\n"
        + "\n\n".join(summary_lines) +
        "\n\n格式要求：\n"
        "## 今日竞品动态摘要\n"
        "（2-3句话概览）\n\n"
        "## 重点事件\n"
        "（逐条列出今天的重要动态）\n\n"
        "## 风险与机会\n"
        "（列出可能影响市场竞争格局的信号）\n\n"
        "## 建议关注\n"
        "（下周需要继续跟踪的方向）"
    )
    response = llm.invoke(prompt)
    return response.content


def generate_comparison_report(analyses: list[dict]) -> str:
    """生成竞品对标分析报告"""
    if len(analyses) < 2:
        return "至少需要两个竞品的数据才能做对标分析。"

    llm = get_llm()
    lines = [f"【{a.get('source','')}】{a.get('summary','')}" for a in analyses]

    response = llm.invoke(
        "请对以下竞品进行横向对标分析，输出对比表格和各自的优势劣势：\n" + "\n".join(lines)
    )
    return response.content
