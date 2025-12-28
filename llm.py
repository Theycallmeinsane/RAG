from langchain_ollama import ChatOllama
from typing import List
class LLM:
    def __init__(self, model_name: str):
        self.llm = ChatOllama(model=model_name)

    def generate(self, messages: List):
        msg=self.llm.invoke(messages)
        return msg
    
