# 竞品动态追踪与智能对标分析系统

基于 LangChain + DeepSeek 的竞品舆情监控平台。

## 快速启动

双击 `start.bat`，或在终端中分别启动：

**后端（终端1）：**
```bash
uvicorn backend.main:app --reload --port 8000
```
访问 http://localhost:8000/docs 查看 API 文档

**前端（终端2）：**
```bash
streamlit run frontend/app.py
```
访问 http://localhost:8501 查看看板

## 项目结构
```
project/
├── backend/
│   ├── main.py              # FastAPI 入口
│   ├── config/settings.py   # 全局配置
│   ├── api/                 # API 路由
│   │   ├── monitor_routes.py   # 监控接口
│   │   └── report_routes.py    # 报告接口
│   ├── services/            # 业务逻辑（核心模块）
│   │   ├── collector_service.py  # 数据采集（成员A）
│   │   ├── analyzer_service.py   # 情感分析（成员B）
│   │   ├── retriever_service.py  # 向量检索（成员C）
│   │   └── report_service.py     # 报告生成
│   └── utils/
│       ├── llm_client.py    # LLM 客户端
│       └── database.py      # SQLite 工具
├── frontend/
│   └── app.py               # Streamlit 看板
├── data/                    # 数据库 & 向量库
├── start.bat
└── requirements.txt
```

## 分工
- **成员A**：`collector_service.py` — 数据采集与爬虫
- **成员B**：`analyzer_service.py` — 情感分析与NER
- **成员C**：`retriever_service.py` — 向量库与RAG检索
- **组长**：`main.py` + `app.py` — 系统集成与看板
