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
   git clone [https://github.com/anshaansar/document-qa-rag.git](https://github.com/anshaansar/document-qa-rag.git)
   cd document-qa-rag
   ```
2. Install the required libraries:
   pip install -r requirements.txt
3. Run the Streamlit app:
   streamlit run app.py
4. Enter your free Gemini API key from Google AI Studio in the sidebar, upload a PDF, and start asking questions!

## Screenshots<img width="1917" height="952" alt="Screenshot 2026-12-29 194053" src="https://github.com/user-attachments/assets/a2ac0e71-f95d-4146-8d72-d228eecb16c0" />
