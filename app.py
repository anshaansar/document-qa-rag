import os
import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS

# 1. Page setup
st.set_page_config(page_title="Document Q&A Assistant", page_icon="📄")
st.title("📄 Document Q&A Assistant (RAG)")
st.write("Upload a PDF and ask questions about its content!")

# 2. Sidebar for API Key and File Upload
with st.sidebar:
    st.header("Setup")
    api_key = st.text_input("Enter your Gemini API Key:", type="password")
    uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key

# 3. Main app logic
if uploaded_file is not None and api_key:
    with st.spinner("Reading and processing PDF..."):
        # Read the PDF text
        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        # Split text into small chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_text(text)

        # Create Embeddings & Store in FAISS Vector Database
        embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
        vector_store = FAISS.from_texts(chunks, embedding=embeddings)

    st.success(f"PDF processed into {len(chunks)} chunks! Ask a question below.")

    # 4. Ask a Question
    user_question = st.text_input("Ask a question about your document:")

    if user_question:
        with st.spinner("Searching document and generating answer..."):
            # Find the 3 most relevant chunks
            docs = vector_store.similarity_search(user_question, k=3)
            context = "\n\n".join([doc.page_content for doc in docs])

            # Send context + question to Gemini
            llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)
            prompt = f"""
            You are a helpful assistant. Answer the question based ONLY on the provided context.
            If the answer is not in the context, say "I couldn't find that information in the document."

            Context:
            {context}

            Question:
            {user_question}
            """
            response = llm.invoke(prompt)

            st.subheader("Answer:")
            if isinstance(response.content, list):
                answer = response.content[0]["text"]
            else:
                    answer = response.content
            st.write(answer)
            

            with st.expander("View source chunks used for this answer"):
                for i, doc in enumerate(docs, 1):
                    st.markdown(f"**Chunk {i}:** {doc.page_content}")

elif not api_key:
    st.info("👈 Please enter your Gemini API Key in the sidebar to begin.")