from typing import List
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain.tools import tool
from langchain_community.retrievers import BM25Retriever
from llm import LLM
from vectorstore import VectorStore
from chunker import Chunker

class RAG:
    def __init__(self, llm, client_name):
        self.llm = LLM(model_name=llm)
        self.vector_store = VectorStore(client_name)
        self.retriever = BM25Retriever(vectorstore=self.vector_store)
        self.chunker = Chunker(type="recursive", chunk_size=1000, chunk_overlap=200)

    
    

        

    