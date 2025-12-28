from typing import List
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain.tools import tool
from langchain_community.retrievers import BM25Retriever
from llm import LLM
from vectorstore import VectorStore

class RAG:
    def __init__(self, llm, client_name):
        self.llm = LLM(model_name=llm)
        self.vector_store = VectorStore(client_name)
        self.retriever = BM25Retriever(vectorstore=self.vector_store)

    def generate_response(self, query: str) -> str:
        relevant_docs = self.retriever.get_relevant_documents(query)
        context = "\n".join([doc.page_content for doc in relevant_docs])

        system_message = SystemMessage(content="You are a helpful assistant.")
        human_message = HumanMessage(content=f"Context: {context}\n\nQuestion: {query}")

        messages = [system_message, human_message]
        response = self.llm.generate(messages)
        return response.content

    