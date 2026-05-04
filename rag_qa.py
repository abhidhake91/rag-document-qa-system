import os
from langchain_ollama import OllamaLLM
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


# ==============================
# STEP 1: LOAD MULTIPLE PDFs
# ==============================

pdf_files = [
    "Data Center Market.pdf",
    "Generative AI Presentation.pdf",
    "Presentation_Role of ICT in Retail.pdf"
]

documents = []

for file in pdf_files:
    loader = PyPDFLoader(file)
    documents.extend(loader.load())


# ==============================
# STEP 2: SPLIT TEXT
# ==============================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)


# ==============================
# STEP 3: EMBEDDINGS
# ==============================
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

if os.path.exists("faiss_index"):
    print("Loading existing vector database...")
    vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
else:
    print("Creating vector database (first time only)...")
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index")
if os.path.exists("faiss_index"):
    print("Loading existing vector database...")
    vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
else:
    print("Creating vector database (first time only)...")
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index")


# ==============================
# STEP 4: LOAD LLM (OLLAMA)
# ==============================

llm = OllamaLLM(model="phi3")


# ==============================
# STEP 5: QUESTION LOOP
# ==============================

while True:
    query = input("\nAsk a question (or type 'exit'): ")

    if query.lower() == "exit":
        break

    # 🔥 SMART RETRIEVAL LOGIC
    if "list" in query.lower() or "all" in query.lower():
        results = vectorstore.similarity_search(query, k=25)
    else:
        results = vectorstore.similarity_search(query, k=5)

    # 🔥 CLEAN CONTEXT
    clean_lines = []

    for doc in results:
        lines = doc.page_content.split("\n")

        for line in lines:
            line = line.strip()

            if (
                len(line) > 5
                and len(line) < 120
                and not any(x in line.lower() for x in ["figure", "table", "image"])
            ):
                clean_lines.append(line)

    context = "\n".join(clean_lines[:40])


    # ==============================
    # 🔥 STRONG PROMPT
    # ==============================

    prompt = f"""
You are an AI assistant.

Follow these rules strictly:
- Answer ONLY from the context
- Do NOT add extra information
- Do NOT hallucinate
- If question asks for list, return ALL items
- Output should be clean and structured

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    print("\nAnswer:\n")
    print(response)