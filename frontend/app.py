"""
Streamlit 看板 — 启动前端界面
运行: streamlit run frontend/app.py
"""
import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="竞品监控看板", page_icon="📊", layout="wide")
st.title("📊 竞品动态追踪与智能对标分析系统")

# ── 侧边栏：功能导航 ──
page = st.sidebar.radio("功能导航", ["📋 今日动态", "🔍 语义检索", "📈 对标分析", "⚙️ 系统操作"])

if page == "📋 今日动态":
    st.header("今日竞品动态")
    if st.button("刷新数据", type="primary"):
        with st.spinner("采集与分析中..."):
            # 采集
            requests.post(f"{API_BASE}/api/monitor/collect")
            # 分析
            resp = requests.get(f"{API_BASE}/api/monitor/analyze")
            if resp.ok:
                data = resp.json()
                for item in data.get("results", []):
                    emoji = "🟢" if item.get("sentiment") == "positive" else ("🔴" if item.get("sentiment") == "negative" else "🟡")
                    with st.expander(f"{emoji} [{item.get('source','')}] {item.get('title','')}"):
                        st.write(f"**情感:** {item.get('sentiment','?')} (置信度: {item.get('confidence',0):.0%})")
                        st.write(f"**关键词:** {', '.join(item.get('keywords',[]))}")
                        st.write(f"**摘要:** {item.get('summary','')}")

    if st.button("生成今日简报", type="primary"):
        resp = requests.get(f"{API_BASE}/api/report/daily")
        if resp.ok:
            st.markdown(resp.json().get("brief", "暂无"))

elif page == "🔍 语义检索":
    st.header("语义检索")
    query = st.text_input("输入查询内容", placeholder="例如：AI功能发布")
    if query and st.button("搜索"):
        resp = requests.get(f"{API_BASE}/api/report/search", params={"q": query})
        if resp.ok:
            for i, r in enumerate(resp.json().get("results", [])):
                st.text_area(f"结果 {i+1}", r, height=100)

elif page == "📈 对标分析":
    st.header("竞品对标分析")
    if st.button("生成对标报告"):
        resp = requests.get(f"{API_BASE}/api/report/comparison")
        if resp.ok:
            st.markdown(resp.json().get("report", "暂无"))

elif page == "⚙️ 系统操作":
    st.header("系统操作")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 重新采集数据", use_container_width=True):
            resp = requests.post(f"{API_BASE}/api/monitor/collect")
            st.success(f"已采集 {resp.json().get('count', 0)} 条数据")
    with col2:
        if st.button("🔧 重建向量索引", use_container_width=True):
            requests.post(f"{API_BASE}/api/report/vectorize")
            st.success("向量索引已重建")
