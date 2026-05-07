# BankBot - RAG Powered Banking Chatbot

BankBot is a Python banking chatbot that uses a DOCX knowledge base, sentence-transformer embeddings, semantic retrieval, Groq, and LLaMA 3.

## Features

- Banking question answering
- DOCX knowledge base
- Sentence Transformer embeddings
- NumPy and scikit-learn similarity search
- Groq + LLaMA 3 response generation
- Streamlit chat UI
- CLI chatbot version

## Project Structure

```txt
Bank_Chatbot/
|
+-- data/
|   +-- Banking_Knowledge_Base.docx
|   +-- kb_docx_embeddings.npy
+-- src/
|   +-- __init__.py
|   +-- chatbot.py
|   +-- doc_loader.py
|   +-- embedder.py
|   +-- retriever.py
+-- .gitignore
+-- app.py
+-- generate_doc.py
+-- main.py
+-- requirements.txt
+-- README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configure Groq

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

## Generate The Knowledge Base Embeddings

If `data/Banking_Knowledge_Base.docx` does not exist, this command creates a starter banking DOCX and generates embeddings:

```bash
python generate_doc.py
```

## Run The CLI Chatbot

```bash
python main.py
```

## Run The Streamlit App

```bash
streamlit run app.py
```

## Sample Questions

- What is KYC?
- What documents are required for opening a bank account?
- What is NEFT?
- What is a fixed deposit?
- Explain EMI.
