from langchain_chroma import Chroma
from embeddings import embeddings

def create_retriever(chunks):
    db = Chroma.from_documents(
    documents = chunks,
    embedding = embeddings,
    persist_directory = "./chroma_db"

     )
    return db.as_retriever(
         search_kwargs={
             "k": 3
         }
    )


