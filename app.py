import streamlit as st
import os
import tempfile
import shutil
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_community.tools import DuckDuckGoSearchRun

# --- SETTINGS ---
CHROMA_PATH = "chroma_db"
# If you didn't pull llama3.2, change this back to "llama3"
MODEL_NAME = "llama3.2" 

st.set_page_config(page_title="AI Researcher Pro", layout="wide")

# Initialize Session
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "db" not in st.session_state:
    st.session_state.db = None

# --- SIDEBAR ---
with st.sidebar:
    st.header("1. Upload Documents")
    uploaded_files = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)
    
    if st.button("🚀 Process Documents"):
        if uploaded_files:
            # CLEAN START: Nuke old DB before indexing new ones
            if os.path.exists(CHROMA_PATH):
                shutil.rmtree(CHROMA_PATH)
            
            with st.spinner("Reading PDFs..."):
                all_docs = []
                for uploaded_file in uploaded_files:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                        tmp.write(uploaded_file.getvalue())
                        loader = PyPDFLoader(tmp.name)
                        all_docs.extend(loader.load())
                    os.unlink(tmp.name)
                
                # BIGGER CHUNKS: 2000 chars ensures we don't lose the point of a paragraph
                splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=250)
                chunks = splitter.split_documents(all_docs)
                
                # Using the same model for everything to avoid dimension errors
                embeddings = OllamaEmbeddings(model=MODEL_NAME)
                st.session_state.db = Chroma.from_documents(
                    documents=chunks,
                    embedding=embeddings,
                    persist_directory=CHROMA_PATH
                )
                st.success(f"Successfully indexed {len(uploaded_files)} files.")
        else:
            st.error("No files uploaded.")

    st.divider()
    web_search = st.checkbox("Use Web Search if PDF fails", value=False)
    
    if st.button("🗑️ Reset Everything"):
        st.session_state.chat_history = []
        if os.path.exists(CHROMA_PATH):
            shutil.rmtree(CHROMA_PATH)
        st.rerun()

# --- CHAT AREA ---
st.title("🚀 Local AI Researcher")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_input := st.chat_input("Ask a question about your files..."):
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        # 1. RETRIEVAL
        context_text = ""
        if st.session_state.db:
            # We look for 5 chunks instead of 3 to get more data
            results = st.session_state.db.similarity_search(user_input, k=5)
            context_text = "\n\n---\n\n".join([doc.page_content for doc in results])
        
        # 2. WEB SEARCH (Optional)
        web_info = ""
        if web_search:
            try:
                search_tool = DuckDuckGoSearchRun()
                web_info = search_tool.run(user_input)
            except:
                web_info = "Web search failed."

        # 3. THE "STRICT" PROMPT
        prompt = f"""
        You are a strict research assistant. Use the provided PDF context to answer the question.
        
        STRICT RULES:
        1. If the answer is NOT in the PDF Context, say: "I cannot find this in the documents."
        2. Do NOT use outside knowledge unless Web Search is explicitly provided.
        3. Answer in the same language as the question.

        PDF CONTEXT:
        {context_text}

        WEB SEARCH CONTEXT:
        {web_info}

        QUESTION:
        {user_input}
        """

        llm = OllamaLLM(model=MODEL_NAME, temperature=0)
        response = llm.invoke(prompt)
        st.markdown(response)

        # 4. DEBUG/SOURCE VIEW
        if context_text:
            with st.expander("🔍 See exactly what the AI read"):
                st.text(context_text)

    st.session_state.chat_history.append({"role": "assistant", "content": response})