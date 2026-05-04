\# 📄 RAG Document Q\&A System (Local + Ollama)



A lightweight \*\*Retrieval-Augmented Generation (RAG)\*\* system that allows you to ask questions over your own documents (PDFs) using \*\*local LLMs via Ollama\*\*.



This project demonstrates how to build a \*\*production-style document Q\&A pipeline\*\* using embeddings, vector search (FAISS), and a local language model.



\---



\## 🚀 Features



\* 📚 Load and process multiple PDF documents

\* ✂️ Smart text chunking using recursive splitting

\* 🔍 Semantic search with FAISS vector database

\* 🧠 Local embeddings using HuggingFace models

\* 🤖 Local LLM inference via Ollama (no API cost)

\* ⚡ Context-aware question answering

\* 🧹 Clean response generation (filtered context)



\---



\## 🏗️ Tech Stack



\* Python

\* LangChain

\* FAISS (Vector Database)

\* HuggingFace Embeddings (`all-MiniLM-L6-v2`)

\* Ollama (LLM - `phi3`)

\* PyPDFLoader



\---



\## 📂 Project Structure



```

RAG\_Document\_QA\_System/

│

├── rag\_qa.py                # Main script

├── faiss\_index/            # Stored vector database (auto-generated)

├── \*.pdf                   # Your input documents (NOT included)

└── README.md

```



\---



\## ⚙️ Setup Instructions



\### 1️⃣ Clone the repository



```bash

git clone https://github.com/your-username/rag-document-qa.git

cd rag-document-qa

```



\---



\### 2️⃣ Install dependencies



```bash

pip install langchain langchain-community langchain-huggingface faiss-cpu ollama

```



\---



\### 3️⃣ Install \& Run Ollama



Download Ollama from: https://ollama.com



Then run:



```bash

ollama run phi3

```



\---



\### 4️⃣ Add your own documents



⚠️ \*\*Important Note\*\*



This repository does NOT include the original PDF files used during development.



👉 You must add your own documents.



Update this section in code:



```python

pdf\_files = \[

&#x20;   "your\_file\_1.pdf",

&#x20;   "your\_file\_2.pdf"

]

```



\---



\### 5️⃣ Run the project



```bash

python rag\_qa.py

```



\---



\## 💡 How It Works



1\. Load PDFs → extract text

2\. Split text into chunks

3\. Convert chunks into embeddings

4\. Store embeddings in FAISS

5\. Retrieve relevant chunks based on query

6\. Pass context to LLM (Ollama)

7\. Generate accurate answers



\---



\## 🔥 Smart Retrieval Logic



\* Uses \*\*k=5\*\* for normal queries

\* Uses \*\*k=25\*\* for "list" or "all" queries

\* Filters noisy text like figures/tables

\* Keeps responses structured and clean



\---



\## ⚠️ Limitations



\* Works best with \*\*clean, text-based PDFs\*\*

\* No UI (CLI-based interaction)

\* Depends on local model performance



\---



\## 📌 Future Improvements



\* Add Streamlit / Web UI

\* Support more file types (DOCX, TXT)

\* Improve ranking with rerankers

\* Add memory/chat history

\* Deploy as API (FastAPI)



\---



\## 🙌 Important Disclaimer



This project is designed for learning and experimentation.



📌 The original PDFs used during development are \*\*not shared\*\* due to content ownership and copyright considerations.



👉 Please use your own documents when running this project.



\---



\## ⭐ If you found this useful



Give it a star ⭐ and feel free to fork \& improve!



\---



