"""
检索与向量化服务 — 成员C负责润色
Text Splitting + FAISS 向量存储 + MMR 检索
"""
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from backend.config.settings import VECTOR_STORE_PATH

# 本地 embedding 模型（免费，无需API key）
EMBEDDING_MODEL = "shibing624/text2vec-base-chinese"

_vector_store = None


def _get_embeddings():
    """获取 embedding 模型（懒加载）"""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def split_documents(articles: list[dict]) -> list[str]:
    """将文章内容切分为语义块"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", "。", "！", "？", "；", ".", " ", ""],
    )
    chunks = []
    for article in articles:
        text = f"{article.get('title','')}\n{article.get('content','')}"
        chunks.extend(splitter.split_text(text))
    return chunks


def build_vector_store(articles: list[dict]):
    """构建向量库（首次运行较慢，需下载模型）"""
    global _vector_store
    chunks = split_documents(articles)
    _vector_store = FAISS.from_texts(chunks, _get_embeddings())
    os.makedirs(VECTOR_STORE_PATH, exist_ok=True)
    _vector_store.save_local(VECTOR_STORE_PATH)
    return _vector_store


def load_vector_store():
    """加载已有向量库"""
    global _vector_store
    if os.path.exists(VECTOR_STORE_PATH):
        _vector_store = FAISS.load_local(
            VECTOR_STORE_PATH,
            _get_embeddings(),
            allow_dangerous_deserialization=True
        )
    return _vector_store


def search_similar(query: str, k: int = 5) -> list[str]:
    """语义检索：返回与查询最相关的文档片段"""
    store = _vector_store or load_vector_store()
    if store is None:
        return ["向量库未初始化，请先运行 build_vector_store"]
    docs = store.max_marginal_relevance_search(query, k=k, fetch_k=k * 2)
    return [d.page_content for d in docs]
