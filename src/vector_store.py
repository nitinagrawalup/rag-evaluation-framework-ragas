# final commenting
from langchain_community.vectorstores import FAISS

def create_vector_store(documents, embeddings):
    """
    Creates a FAISS index from documents. 
    Lightweight and fast for your i3 processor.
    """
    return FAISS.from_documents(documents, embeddings)

"""def save_vector_store(vector_store, path="faiss_index"):
    vector_store.save_local(path)
"""
def load_vector_store(path, embeddings):
    return FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True # LangChain (specifically in vector store integrations like Faiss
    )

def query_vector_store(vector_store, query, top_k=5):
    """
    Optimized for 4GB RAM: Increasing top_k to 5 ensures 
    cheap products are found even if semantic match is low.
    """
    return vector_store.similarity_search(query, k=top_k)