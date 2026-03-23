import os
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision
from langchain_groq import ChatGroq
from ragas.llms import LangchainLLMWrapper # <--- NEW IMPORT
from src.embeddings import load_embeddings 
# working but not that good
# def evaluate_rag(query, context, answer, ground_truth):
#     # 1. Initialize the base LangChain model
#     base_llm = ChatGroq(
#         model="llama-3.3-70b-versatile",
#         temperature=0,
#         groq_api_key=os.getenv("GROQ_API_KEY")
#     )
    
#     # 2. Wrap it for Ragas compatibility
#     evaluator_llm = LangchainLLMWrapper(base_llm) # <--- CRITICAL FIX

#     # 3. Local Embeddings (MiniLM)
#     embeddings = load_embeddings() 

#     # 4. Prepare Dataset
#     dataset = Dataset.from_dict({
#         "question": [query],
#         "answer": [answer],
#         "contexts": [[context]], 
#         "ground_truth": [ground_truth]
#     })

#     # 5. Run Evaluation
#     result = evaluate(
#         dataset=dataset,
#         metrics=[faithfulness, answer_relevancy, context_precision],
#         llm=evaluator_llm, # Pass the wrapped LLM
#         embeddings=embeddings,
#     )

#     return result

# ============================================================ #
# import os
# from datasets import Dataset
# from ragas import evaluate
# from ragas.metrics import faithfulness, answer_relevancy, context_precision
# from langchain_groq import ChatGroq
# from ragas.llms import LangchainLLMWrapper 
# from src.embeddings import load_embeddings 

# def evaluate_rag(query, context, answer, ground_truth):
#     # Using Llama-3.3-70b for high-quality evaluation
#     base_llm = ChatGroq(
#         model="llama-3.3-70b-versatile",
#         temperature=0,
#         groq_api_key=os.getenv("GROQ_API_KEY")
#     )
    
#     # CRITICAL: Wrap for Ragas compatibility
#     evaluator_llm = LangchainLLMWrapper(base_llm)
#     embeddings = load_embeddings() 

#     dataset = Dataset.from_dict({
#         "question": [query],
#         "answer": [answer],
#         "contexts": [[context]], 
#         "ground_truth": [ground_truth]
#     })

#     # Bind the LLM to metrics to prevent parsing errors
#     faithfulness.llm = evaluator_llm
#     answer_relevancy.llm = evaluator_llm
#     context_precision.llm = evaluator_llm

#     result = evaluate(
#         dataset=dataset,
#         metrics=[faithfulness, answer_relevancy, context_precision],
#         llm=evaluator_llm,
#         embeddings=embeddings,
#     )

#     return result

import os
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision
from langchain_groq import ChatGroq
from ragas.llms import LangchainLLMWrapper 
from src.embeddings import load_embeddings 

def evaluate_rag(query, context, answer, ground_truth):
    base_llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    
    evaluator_llm = LangchainLLMWrapper(base_llm)
    embeddings = load_embeddings() 

    dataset = Dataset.from_dict({
        "question": [query],
        "answer": [answer],
        "contexts": [[context]], 
        "ground_truth": [ground_truth]
    })

    # MANDATORY: Bind the LLM to each metric
    faithfulness.llm = evaluator_llm
    answer_relevancy.llm = evaluator_llm
    context_precision.llm = evaluator_llm

    result = evaluate(
        dataset=dataset,
        metrics=[faithfulness, answer_relevancy, context_precision],
        llm=evaluator_llm,
        embeddings=embeddings,
    )

    return result