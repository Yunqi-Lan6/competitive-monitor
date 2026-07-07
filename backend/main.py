"""
FastAPI 主入口 — 启动后端服务 + 托管前端页面
运行: uvicorn backend.main:app --reload --port 8000
"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from backend.api import monitor_routes, report_routes
from backend.utils.database import init_db

app = FastAPI(
    title="竞品动态追踪与智能对标分析系统",
    description="基于 LangChain + DeepSeek 的竞品舆情监控平台",
    version="1.0.0",
)

# 允许跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(monitor_routes.router)
app.include_router(report_routes.router)

# 托管前端静态资源（CSS/JS）
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=os.path.join(FRONTEND_DIR, "static")), name="static")


@app.on_event("startup")
def startup():
    """启动时初始化数据库"""
    init_db()


@app.get("/")
def serve_frontend():
    """产品前端页面"""
    return FileResponse(os.path.join(FRONTEND_DIR, "templates", "index.html"))


@app.get("/api/health")
def health():
    """健康检查"""
    return {"status": "ok", "version": "1.0.0"}
