@echo off
cd /d D:\subject\short_term\project

echo ========================================
echo  竞品动态追踪与智能对标分析系统
echo ========================================
echo.
echo  正在启动服务...

call ..\anthropic-langchain-lab\venv\Scripts\activate
pip install -r requirements.txt -q 2>nul
echo.
echo  打开浏览器访问: http://127.0.0.1:8000
echo  产品看板      http://127.0.0.1:8000/
echo  API文档       http://127.0.0.1:8000/docs
echo.
echo  按 Ctrl+C 停止
echo ========================================

uvicorn backend.main:app --reload --port 8000
