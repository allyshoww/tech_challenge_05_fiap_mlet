"""RAG Pipeline: embedding + vector store + retriever."""
import logging
import os

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

logger = logging.getLogger(__name__)

CHROMA_DIR = os.getenv("CHROMA_PERSIST_DIR", "./data/chroma")

_vectorstore = None


def get_vectorstore() -> Chroma:
    """Retorna instância singleton do vector store."""
    global _vectorstore
    if _vectorstore is None:
        _vectorstore = Chroma(
            persist_directory=CHROMA_DIR,
            embedding_function=OpenAIEmbeddings(),
        )
    return _vectorstore


def ingest_documents(texts: list[str], metadatas: list[dict] | None = None) -> int:
    """Ingere documentos no vector store.

    Args:
        texts: Lista de textos para indexar.
        metadatas: Metadados opcionais por documento.

    Returns:
        Número de chunks indexados.
    """
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.create_documents(texts, metadatas=metadatas)

    vs = get_vectorstore()
    vs.add_documents(chunks)
    logger.info("Indexados %d chunks no vector store", len(chunks))
    return len(chunks)


def retrieve_context(query: str, k: int = 4) -> list[str]:
    """Recupera contextos relevantes para a query.

    Args:
        query: Pergunta do usuário.
        k: Número de documentos a retornar.

    Returns:
        Lista de textos relevantes.
    """
    vs = get_vectorstore()
    docs = vs.similarity_search(query, k=k)
    return [doc.page_content for doc in docs]
