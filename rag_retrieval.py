from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint,HuggingFaceEmbeddings
from langchain.retrievers import EnsembleRetriever
from langchain.retrievers.multi_query import MultiQueryRetriever
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
load_dotenv()

embedding_model = HuggingFaceEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')

vector_store = Chroma(
    persist_directory="./legal_db",
    embedding_function=embedding_model
)

llm = HuggingFaceEndpoint(repo_id='Kwaipilot/KAT-Dev')
model = ChatHuggingFace(llm=llm)

def retrieve(query):

    multi_retriever = MultiQueryRetriever.from_llm(
        retriever=vector_store.as_retriever(search_kwargs={'k':5}),
        llm=model
    )

    hybrid_retriver = EnsembleRetriever(
        retrievers=[multi_retriever],
        weights=[1]
    )
    results = hybrid_retriver.invoke(query)

    return results
