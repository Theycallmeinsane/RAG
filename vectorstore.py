import chromadb

class VectorStore():
    def __init__(self, client_name):
        self.client = chromadb.Client(chromadb.config.Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=r'vectordb/'+client_name
        ))
        
    def create_collection(self, name):
        return self.client.create_collection(name=name)