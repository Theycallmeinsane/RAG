import chromadb
from typing import List
from langchain_ollama import OllamaEmbeddings

class VectorStore():
    def __init__(self, client_name):
        self.client = chromadb.Client(chromadb.config.Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=r'vectordb/'+client_name,
            
        ))

    def create_collection(self, collection_name):
        embedding_function = OllamaEmbeddings(model="qwen3-embedding:0.6b", embedding_type="embeddings")
        self.collection = self.client.get_or_create_collection(name=collection_name, embedding_function=embedding_function)

    def add(self, ids: List[str], documents:List[str], metadatas: List[dict]):
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )

    def query(self, query_texts: str, n_results: int = 5):
        results = self.collection.query(
            query_texts=[query_texts],
            n_results=n_results,
            include=['metadatas', 'documents']
        )
        return results
    

