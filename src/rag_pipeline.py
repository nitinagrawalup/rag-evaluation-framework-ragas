# from src.vector_store import query_vector_store

# def retrieve_context(vector_store, query):
#     # k=10 is the entire catalog. Since you only have 10 products, 
#     # let's just feed the LLM everything that's even slightly relevant.
#     # On 4GB RAM, 10 products is still a tiny amount of data.
#     results = query_vector_store(vector_store, query, top_k=6)
    
#     context = "\n\n".join([doc.page_content for doc in results])
#     return context

from src.vector_store import query_vector_store

def retrieve_context(vector_store, query):
    """
    Retrieves and structures context with Source Tags.
    This is the #1 fix for 'faithfulness: nan' issues.
    """
    # top_k=6 ensures we catch the policy docs even if product specs 
    # look more 'similar' to the query.
    results = query_vector_store(vector_store, query, top_k=6)
    
    context_parts = []
    for i, doc in enumerate(results):
        # We wrap each document in a Source block.
        # This allows the Ragas evaluator to map specific facts to specific sources.
        content = doc.page_content.strip()
        context_parts.append(f"[SOURCE {i+1}]: {content}")
    
    # Joining with double newlines keeps the information isolated.
    context = "\n\n".join(context_parts)
    return context