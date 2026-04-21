"""Vector store initialization and access helpers for Phase 1."""

from langchain_community.vectorstores import Chroma
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

from src.personas import PERSONAS

# Cache one in-memory vector store instance for reuse during process lifetime.
_VECTOR_STORE: Chroma | None = None
_EMBEDDINGS: HuggingFaceEmbeddings | None = None


def _build_embeddings() -> HuggingFaceEmbeddings:
    """Create the embedding model used for persona and query encoding."""
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        encode_kwargs={"normalize_embeddings": True},
    )


def get_embeddings() -> HuggingFaceEmbeddings:
    """Return a cached embeddings object to avoid repeated model reloads."""
    global _EMBEDDINGS
    if _EMBEDDINGS is None:
        _EMBEDDINGS = _build_embeddings()
    return _EMBEDDINGS


def initialize_vector_store() -> Chroma:
    """Initialize an in-memory Chroma vector store with all bot personas."""
    global _VECTOR_STORE

    embeddings = get_embeddings()
    texts = [persona["persona"] for persona in PERSONAS]
    metadatas = [
        {
            "bot_id": persona["bot_id"],
            "bot_name": persona["bot_name"],
            "persona": persona["persona"],
        }
        for persona in PERSONAS
    ]
    ids = [persona["bot_id"] for persona in PERSONAS]

    _VECTOR_STORE = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        ids=ids,
        collection_name="grid07_phase1_personas",
        collection_metadata={"hnsw:space": "cosine"},
    )
    return _VECTOR_STORE


def get_vector_store() -> Chroma:
    """Return the cached vector store, creating it if needed."""
    if _VECTOR_STORE is None:
        return initialize_vector_store()
    return _VECTOR_STORE
