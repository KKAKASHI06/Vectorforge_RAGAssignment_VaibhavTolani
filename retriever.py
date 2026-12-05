from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever


# 1. Load PDF

BASE_DIR = Path(__file__).parent
PDF_PATH = BASE_DIR / "campus_handbook.pdf"

if not PDF_PATH.exists():
    raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

loader = PyPDFLoader(str(PDF_PATH))
documents = loader.load()


# 2. Split documents into chunks

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

for i, chunk in enumerate(chunks):
    chunk.metadata["chunk_id"] = f"chunk_{i}"

# 3. Create embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Create ChromaDB vector store

# 4. Load existing ChromaDB

vector_store = Chroma(
    collection_name="vectorforge_handbook",
    embedding_function=embeddings,
    persist_directory=str(BASE_DIR / "chroma_db")
)


# 5. Create BM25 Retriever

bm25_retriever = BM25Retriever.from_documents(chunks)


# 6. Create Semantic Retriever

semantic_retriever = vector_store.as_retriever(
    search_kwargs={"k": 10}
)


# 7. Keyword Search

def keyword_search(query, k=3):
    bm25_retriever.k = k
    return bm25_retriever.invoke(query)


# 8. Semantic Search

def semantic_search(query, k=3):
    return vector_store.similarity_search(query, k=k)


# 9. Hybrid Search using EnsembleRetriever (RRF)

hybrid_retriever = EnsembleRetriever(
    retrievers=[
        bm25_retriever,
        semantic_retriever
    ],
    weights=[0.5, 0.5]
)


def hybrid_search(query, k=3):
    bm25_retriever.k = 10
    results = hybrid_retriever.invoke(query)
    return results[:k]


# 10. Print indexing information

print("\n========== VECTORFORGE ==========")
print("PDF pages loaded:", len(documents))
print("Total chunks created:", len(chunks))


