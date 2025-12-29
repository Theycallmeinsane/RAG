from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter
from file import FileExtractor

class Chunker:
    def __init__(self, type: str, chunk_size: int = 1000, chunk_overlap: int = 200):
        if type.lower() == "recursive":
            self.splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
        else:
            self.splitter = CharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )

    
    def chunk_text(self, text: str):
        return self.splitter.split_text(text)
    




if __name__ == "__main__":
    file_path = r"C:\Users\Muhammad Hadi\Desktop\Documents\Muhammad-Hadi-EMJDEAI-Cover-Letter.pdf"
    extractor = FileExtractor(file_path)
    text = extractor.extract_text()

    chunker = Chunker(type="recursive", chunk_size=500, chunk_overlap=50)
    chunks = chunker.chunk_text(text)

    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}:\n{chunk}\n{'-'*40}\n")
