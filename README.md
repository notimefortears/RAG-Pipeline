🚀 Local AI Researcher (RAG)

A high-performance, private, and fully local Retrieval-Augmented Generation (RAG) system. This tool allows you to chat with your PDF documents and verify information via web search without any data ever leaving your machine.
📂 Project Overview

This application turns your local machine into a powerful research station. It uses Llama 3.2 to "read" your documents and ChromaDB to store them as mathematical vectors. When you ask a question, the system finds the most relevant parts of your PDFs and feeds them to the AI to ensure accurate, grounded answers.
Key Features:

    100% Privacy: No cloud APIs, no data leaks. Everything runs on your local hardware via Ollama.

    Hybrid Research: Simultaneously query local PDF knowledge and real-time DuckDuckGo web search.

    Source Inspector: A built-in debug view to see exactly which text chunks from the PDF the AI is analyzing.

    Context Management: Optimized chunking (2000 chars) ensures the AI understands full paragraphs rather than fragmented sentences.

    Auto-Cleanup: Prevents database contamination by refreshing the vector index between different research sessions.

🛠️ Tech Stack

    Frontend: Streamlit

    Orchestration: LangChain

    Vector Database: ChromaDB

    Local Models: Ollama (Llama 3.2 + Nomic-Embed-Text)

🚀 Setup & Installation
1. Prerequisites

Ensure you have Ollama installed on your machine. Once installed, pull the required models:
Bash

ollama pull llama3.2
ollama pull nomic-embed-text

2. Installation

Clone the repository and set up the Python environment:
Bash

# Clone the repo
git clone https://github.com/your-username/local-rag-researcher.git
cd local-rag-researcher

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install streamlit langchain langchain-community langchain-ollama langchain-chroma pypdf duckduckgo-search

3. Running the Application

Start the Streamlit server:
Bash

streamlit run app.py

💡 How it Works

    Document Ingestion: PDFs are parsed and split into 2000-character chunks with a 250-character overlap to maintain semantic continuity.

    Vector Embedding: nomic-embed-text converts these chunks into high-dimensional vectors stored in a local ChromaDB instance.

    Semantic Retrieval: When a query is made, the system performs a similarity search to retrieve the top 5 most relevant context windows.

    Inference: The AI (Llama 3.2) synthesizes the retrieved PDF context (and optional Web results) to generate a response.

🛠️ Development Commands

A Makefile is included for common tasks:

    make run: Start the app.

    make clean: Delete the local vector database and cache files.

    make setup: Install all requirements and pull Ollama models.

📄 License

MIT License - feel free to use and modify for your own local research needs.