import os
from langchain_groq import ChatGroq

class LLM:
    def __init__(self):
        self.model_name = "llama-3.1-8b-instant"
        self.llm = ChatGroq(
            model=self.model_name,
            temperature=0, # Temperature 0 is CRITICAL for e-commerce accuracy
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    def generate(self, context, query):
        prompt = f"""
        SYSTEM INSTRUCTION:
        You are an E-commerce Support Expert. 
        Use the following Context to answer the User Question.
        
        STRICT RULES:
        1. If the answer isn't in the Context, say: "I'm sorry, I don't have that information in my records."
        2. Do not use outside knowledge.
        3. Be concise and professional.

        Context:
        {context}

        User Question:
        {query}

        Final Answer:
        """
        response = self.llm.invoke(prompt)
        return response.content