"""
数据库工具：SQLite 存储采集数据与情感分析结果
"""
import sqlite3
import json
from datetime import datetime
from backend.config.settings import DATABASE_PATH


def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库表"""
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            title TEXT NOT NULL,
            url TEXT,
            content TEXT,
            published_at TEXT,
            fetched_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS sentiment_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            article_id INTEGER,
            sentiment TEXT,
            confidence REAL,
            keywords TEXT,
            entities TEXT,
            analyzed_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (article_id) REFERENCES articles(id)
        );

        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()


def insert_article(source: str, title: str, url: str, content: str, published_at: str = None):
    """插入一篇文章"""
    conn = get_db()
    conn.execute(
        "INSERT INTO articles (source, title, url, content, published_at) VALUES (?, ?, ?, ?, ?)",
        (source, title, url, content, published_at or datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def get_all_articles():
    """获取所有文章"""
    conn = get_db()
    rows = conn.execute("SELECT * FROM articles ORDER BY fetched_at DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]
