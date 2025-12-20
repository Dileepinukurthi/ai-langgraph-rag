# 🤖 Agentic RAG with LangGraph

![Python](https://img.shields.io/badge/python-3.11-blue)
![LangChain](https://img.shields.io/badge/LangChain-0.1.x-green)
![LangGraph](https://img.shields.io/badge/LangGraph-agentic-orange)
![Azure OpenAI](https://img.shields.io/badge/Azure-OpenAI-blue)
![Qdrant](https://img.shields.io/badge/Qdrant-VectorDB-red)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-ff4b4b)
![Tests](https://img.shields.io/badge/tests-pytest-success)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## 📌 Overview

This project demonstrates an **agentic AI pipeline** built using **LangGraph**, **LangChain**, and **LangSmith**.  
The system intelligently routes user queries between:

- 🌤 Real-time Weather Information (OpenWeatherMap API)
- 📄 Document Question Answering (RAG) over user-uploaded PDF files

The application uses **Azure OpenAI** for LLM inference and embeddings, **Qdrant (local in-memory)** as a vector database, and **Streamlit** for an interactive chat interface.

---

## ✨ Key Features

- 🔀 Agentic routing using LangGraph
- 📄 PDF upload and Retrieval-Augmented Generation (RAG)
- 🌤 Live weather data integration
- 🧠 Azure OpenAI chat and embeddings
- 🧩 Vector storage using Qdrant (local)
- 📊 Automatic tracing using LangSmith
- 🖥 Streamlit-based chat UI
- 🧪 Unit testing with pytest

---

---

## 🛠 Tech Stack

- Python 3.11
- Azure OpenAI
  - Chat Model: gpt-5.1-chat
  - Embeddings: text-embedding-3-large
- LangChain
- LangGraph
- LangSmith
- Qdrant (local in-memory)
- Streamlit
- OpenWeatherMap API
- pytest

---
---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
AZURE_OPENAI_ENDPOINT=https://<your-resource-name>.openai.azure.com/
AZURE_OPENAI_API_KEY=<your-azure-openai-key>
AZURE_OPENAI_API_VERSION=2024-12-01-preview

AZURE_OPENAI_CHAT_DEPLOYMENT=<chat-deployment-name>
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=<embedding-deployment-name>

OPENWEATHER_API_KEY=<your-openweather-api-key>

LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=<your-langsmith-api-key>
LANGCHAIN_PROJECT=ai-langgraph-rag
```
---

## 🚀 Setup & Run

### 1️⃣ Clone the repository

```bash
git clone <repository-url>
cd ai-langgraph-rag
```

### 2️⃣ Create virtual environment
```
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Install dependencies
```
pip install -r requirements.txt
```

### 4️⃣ Run the application
```
streamlit run streamlit_app.py
```

# 🧠 How It Works
## 🔀 LangGraph Routing

Weather-related queries → Weather API node

All other queries → RAG pipeline

## 📄 RAG Pipeline

User uploads a PDF

Text is extracted using PyPDFLoader

Text is split into chunks

Embeddings are generated using Azure OpenAI

Data is stored in Qdrant (local in-memory)

Relevant chunks are retrieved and summarized by the LLM

## 📊 LangSmith Evaluation

LangSmith enables:

Prompt and response tracing

Routing decision visibility

RAG context inspection

## 🧪 Testing

Unit tests focus on application logic and avoid live API calls.

```
pytest
```




