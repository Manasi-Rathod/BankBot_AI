# BankBot – RAG Powered Banking Chatbot

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![LLM](https://img.shields.io/badge/LLM-LLaMA%203-green)
![Groq](https://img.shields.io/badge/API-Groq-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## Overview

**BankBot** is an intelligent **Retrieval-Augmented Generation (RAG)** based banking chatbot developed using Python.
It leverages a DOCX-based banking knowledge base, semantic embeddings, and the power of **Groq + LLaMA 3** to provide accurate and context-aware responses to banking-related queries.

The chatbot supports both:

* **Command Line Interface (CLI)**
* **Interactive Streamlit Web Application**

BankBot is designed to demonstrate modern AI concepts such as:

* Semantic Search
* Vector Embeddings
* Retrieval-Augmented Generation (RAG)
* LLM-based Question Answering
* Banking Knowledge Automation

---

# Features

* AI-powered banking assistant
* Retrieval-Augmented Generation (RAG) architecture
* DOCX-based custom knowledge base
* Sentence Transformer embeddings
* Semantic similarity search using NumPy & scikit-learn
* Groq API integration with LLaMA 3
* Streamlit-based professional chatbot UI
* CLI chatbot support
* Fast and lightweight implementation
* Easy to extend with custom banking documents

---

# Tech Stack

| Technology            | Purpose                   |
| --------------------- | ------------------------- |
| Python                | Core backend development  |
| Streamlit             | Web interface             |
| Sentence Transformers | Text embeddings           |
| NumPy                 | Vector operations         |
| scikit-learn          | Similarity search         |
| Groq API              | LLM inference             |
| LLaMA 3               | Response generation       |
| python-docx           | DOCX knowledge extraction |

---

# Project Structure

```txt
Bank_Chatbot/
│
├── data/
│   ├── Banking_Knowledge_Base.docx
│   └── kb_docx_embeddings.npy
│
├── src/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── doc_loader.py
│   ├── embedder.py
│   └── retriever.py
│
├── .gitignore
├── app.py
├── generate_doc.py
├── main.py
├── requirements.txt
└── README.md
```

---

# System Architecture

<img width="1122" height="1402" alt="ChatGPT Image May 7, 2026, 06_48_07 PM" src="https://github.com/user-attachments/assets/0126a8bc-94aa-41aa-8e37-69ae7b698675" />


---

# Installation Guide

## 1. Clone The Repository

```bash
git clone https://github.com/Manasi-Rathod/BankBot_AI.git
```

## 2. Navigate To Project Directory

```bash
cd BankBot_AI
```

## 3. Create Virtual Environment

```bash
python -m venv venv
```

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# Generate Knowledge Base Embeddings

Run the following command to:

* Create the banking DOCX knowledge base (if not present)
* Generate semantic embeddings

```bash
python generate_doc.py
```

---

# Running The Application

## Run CLI Chatbot

```bash
python main.py
```

---

## Run Streamlit Web Application

```bash
streamlit run app.py
```

After running, open the local Streamlit URL in your browser.

---

# Sample Banking Questions

You can ask queries like:

* What is KYC?
* What documents are required to open a bank account?
* Explain NEFT and RTGS.
* What is a Fixed Deposit?
* What is EMI?
* What is internet banking?
* What are the benefits of mobile banking?
* Explain savings and current accounts.

---

# RAG Workflow

## Step 1 — Knowledge Base Loading

The chatbot reads banking information from:

```txt
Banking_Knowledge_Base.docx
```

---

## Step 2 — Text Embedding Generation

Sentence Transformers convert banking text into dense vector embeddings.

---

## Step 3 — Semantic Retrieval

The system retrieves the most relevant banking information using cosine similarity.

---

## Step 4 — LLM Response Generation

Relevant context is sent to **LLaMA 3 via Groq API** for intelligent response generation.

---

# Future Enhancements

* Multi-document support
* PDF knowledge base integration
* Voice-enabled banking assistant
* Authentication system
* Real-time banking APIs
* Conversation memory
* Deployment on cloud platforms
* Multilingual chatbot support

---

# Learning Outcomes

This project demonstrates practical implementation of:

* Retrieval-Augmented Generation (RAG)
* Natural Language Processing (NLP)
* Semantic Search
* Vector Databases & Embeddings
* Large Language Models (LLMs)
* AI-powered Chatbot Development

---

# Author

**Manasi Rathod**

AI/ML Enthusiast | Python Developer | Generative AI Learner

GitHub Repository:
[BankBot_AI Repository](https://github.com/Manasi-Rathod/BankBot_AI?utm_source=chatgpt.com)

---

