import os
from dotenv import load_dotenv
from data.products import get_products
from src.document_loader import create_documents
from src.embeddings import load_embeddings
from src.vector_store import create_vector_store
from src.rag_pipeline import retrieve_context
from langchain_groq import ChatGroq
from src.ragas_eval import evaluate_rag
from src.llm_pipeline import LLM
from config.settings import QUERY
from config.settings import ground_truth

# Load environment variables (GROQ_API_KEY)
load_dotenv()

# Step 1: Data Setup (Low RAM overhead)
products = get_products()
documents = create_documents(products)

# Step 2: Embeddings (Small ~80MB model)
embeddings = load_embeddings()

# Step 3: Vector DB (CPU-bound, safe for 4GB RAM)
vector_store = create_vector_store(documents, embeddings)

# Step 4: Retrieval
context = retrieve_context(vector_store, QUERY)


# Step 5: Cloud-Based Generation
model_pipeline = LLM() 
response = model_pipeline.generate(context, QUERY)

print(f"QUERY: {QUERY}")
print(f"RESPONSE: {response}")

# Step 6: Evaluation
result = evaluate_rag(QUERY, context, response, ground_truth)
print("\n RAGAS SCORE:\n", result)
