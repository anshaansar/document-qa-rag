# Document Q&A Assistant (RAG)

A beginner-friendly **Retrieval-Augmented Generation (RAG)** web application that allows users to upload any PDF document and ask questions about its content. Built with Python, Streamlit, LangChain, FAISS, and Google Gemini.

## Features
- Upload any PDF document (resumes, research papers, study notes, etc.)
- Automatically splits the document into chunks and creates vector embeddings
- Uses **FAISS** vector database to retrieve the most relevant sections
- Generates grounded, accurate answers using **Google Gemini** (`gemini-3.5-flash-lite`)
- Displays the exact **source chunks** used to generate each answer

## Tech Stack
- **Language:** Python
- **Frontend / UI:** Streamlit
- **Framework:** LangChain
- **Vector Database:** FAISS (`faiss-cpu`)
- **AI / Embeddings:** Google Gemini API (`gemini-embedding-001` & `gemini-3.5-flash-lite`)
- **PDF Parsing:** PyPDF

## How to Run Locally
1. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/document-qa-rag.git](https://github.com/YOUR_USERNAME/document-qa-rag.git)
   cd document-qa-rag