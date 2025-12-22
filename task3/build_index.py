import os
import time
import shutil
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def build_index():
    start_time = time.time()
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    kb_path = os.path.join(current_dir, "../task2/knowledge_base")
    persist_directory = os.path.join(current_dir, "chroma_db")
    
    print(f"Loading documents from {kb_path}...")
    
    if not os.path.exists(kb_path):
        raise FileNotFoundError(f"Knowledge base path not found: {kb_path}")

    loader = DirectoryLoader(kb_path, glob="**/*.md", loader_cls=TextLoader)
    documents = loader.load()
    print(f"Loaded {len(documents)} documents.")
    
    print("Splitting texts...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks.")
    
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    print(f"Initializing embedding model: {model_name}")
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    
    print(f"Creating ChromaDB index in {persist_directory}")
    
    if os.path.exists(persist_directory):
        shutil.rmtree(persist_directory)
        
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory
    )
    
    end_time = time.time()
    duration = end_time - start_time
    print(f"Index created successfully in {duration:.2f} seconds")
    
    return vectorstore, duration, len(chunks), model_name

def test_index(vectorstore):
    print("\n--- Testing Index ---")
    query = "Who is Alexandar?"
    print(f"Query: {query}")
    
    results = vectorstore.similarity_search(query, k=3)
    
    for i, res in enumerate(results):
        print(f"\nResult {i+1}:")
        print(f"Source: {res.metadata.get('source')}")
        print(f"Content snippet: {res.page_content[:200]}...")
        
    return results

if __name__ == "__main__":
    try:
        vectorstore, duration, num_chunks, model = build_index()
        results = test_index(vectorstore)
        
        with open("index_info.txt", "w") as f:
            f.write(f"Model: {model}\n")
            f.write(f"Chunks: {num_chunks}\n")
            f.write(f"Generation Time: {duration:.2f}s\n")

    except Exception as e:
        print(f"An error occurred: {e}")
