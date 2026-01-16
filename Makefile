# Variables
PYTHON = ./venv/bin/python3
PIP = ./venv/bin/pip
STREAMLIT = ./venv/bin/streamlit

.PHONY: run install clean help

help:
	@echo "Available commands:"
	@echo "  make run      - Start the Streamlit AI app"
	@echo "  make install  - Install/Update all dependencies"
	@echo "  make clean    - Remove the vector database and temporary files"

run:
	$(STREAMLIT) run app.py

install:
	$(PIP) install --upgrade pip
	$(PIP) install langchain langchain-community langchain-ollama langchain-chroma pypdf streamlit

clean:
	rm -rf chroma_db
	rm -rf __pycache__
	@echo "Database and cache cleared."