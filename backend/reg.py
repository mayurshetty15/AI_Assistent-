from langchain_community.llms import Ollama
from langchain_community.vectorstores import Pinecone
from langchain.embeddings import OllamaEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.document_loaders import TextLoader
import pinecone
from config import PINECONE_API_KEY, INDEX_NAME

# Load local LLaMA via Ollama
llm = Ollama(model="llama3")

embeddings = OllamaEmbeddings(model="llama3")

# Init Pinecone
pinecone.init(api_key=PINECONE_API_KEY)

def create_vector_db():
    loader = TextLoader("../data/knowledge.txt")
    docs = loader.load()

    splitter = CharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    texts = splitter.split_documents(docs)

    Pinecone.from_documents(texts, embeddings, index_name=INDEX_NAME)

def ask_jarvis(query):
    vectorstore = Pinecone.from_existing_index(INDEX_NAME, embeddings)
    docs = vectorstore.similarity_search(query)

    context = " ".join([d.page_content for d in docs])

    prompt = f"""
    You are Jarvis AI assistant.
    Context: {context}
    Question: {query}
    Answer:
    """

    return llm.invoke(prompt)
