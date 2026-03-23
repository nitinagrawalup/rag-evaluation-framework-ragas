from langchain.schema import Document

def create_documents(products):
    """
    Safe loader mapping standardized keys to LangChain Documents.
    """
    documents = []
    for item in products:
        documents.append(
            Document(
                page_content=item["content"],
                metadata={
                    "id": item["id"], 
                    "category": item["category"]
                }
            )
        )
    return documents