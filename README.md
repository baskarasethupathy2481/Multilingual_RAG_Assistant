# 🇯🇵 Multilingual Agentic RAG AI Assistant

A production-oriented **Generative AI application** that allows users to upload English or Japanese PDF documents and ask questions using natural language.

The system combines **RAG, vector search, LangGraph, LLMs, FastAPI, Streamlit, and Docker** to generate grounded answers with document-level source references.

## 🚀 Features

- 📄 PDF document ingestion
- ✂️ Recursive text chunking
- 🔢 Semantic embeddings
- 🗄️ Chroma vector database
- 🔎 Similarity-based retrieval
- 🤖 LLM-powered answer generation
- 🧠 LangGraph-based Agentic RAG workflow
- ✅ Document relevance grading
- 🇯🇵 Japanese + English question answering
- 📚 Source/page references
- ⚡ FastAPI backend
- 🖥️ Streamlit frontend
- 📊 RAG evaluation pipeline
- 🐳 Docker/Docker Compose support

## 🏗️ Architecture

```text
                    USER
                     │
                     ▼
              ┌──────────────┐
              │ Streamlit UI │
              └──────┬───────┘
                     │
                     ▼
              ┌──────────────┐
              │   FastAPI    │
              └──────┬───────┘
                     │
                     ▼
               PDF Processing
                     │
                     ▼
                Chunking
                     │
                     ▼
              Embedding Model
                     │
                     ▼
             Chroma Vector DB
                     │
                     ▼
                Retriever
                     │
                     ▼
             Relevance Grader
                │         │
              YES         NO
                │         │
                ▼         ▼
             LLM      No Relevant
                │       Context
                ▼
          Answer + Sources
```

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| LLM | ollama |
| GenAI Framework | LangChain |
| Agent Workflow | LangGraph |
| Vector Database | Chroma |
| API | FastAPI |
| Frontend | Streamlit |
| PDF Processing | PyPDF |
| Validation | Pydantic |
| Deployment | Docker |
| Evaluation | Custom RAG evaluation pipeline |

## 📁 Project Structure

```text
multilingual-rag-assistant/
│
├── app/
│   ├── main.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── rag.py
│   └── graph.py
│
├── frontend/
│   └── app.py
│
├── evaluation/
│   ├── questions.json
│   ├── evaluate.py
│   └── run_evaluation.py
│
├── data/
│   └── documents/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository and install dependencies:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd multilingual-rag-assistant

pip install -r requirements.txt
```

Create a `.env` file:

```text
GROQ_API_KEY=your_api_key_here
```

Never commit the `.env` file to GitHub.

## ▶️ Run Locally

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Start the Streamlit frontend:

```bash
streamlit run frontend/app.py
```

## 🐳 Run with Docker

```bash
docker compose up --build
```

## 💬 Example Questions

### English

```text
What AI skills are required?
```

### Japanese

```text
必要なAIスキルは何ですか？
```

The application retrieves relevant document sections and generates an answer using the retrieved context.

## 📊 Evaluation

The project includes a basic evaluation pipeline for measuring answer quality against expected keywords.

Example:

```text
Question: What AI skills are required?
Score: 100%

Question: What cloud skills are required?
Score: 83%

Average Score: 91.5%
```

Evaluation results should be updated with the actual results from your final test dataset.

## 🔐 Safety Against Hallucination

The system is designed to:

1. Retrieve relevant document context.
2. Grade retrieved context for relevance.
3. Generate answers using the available context.
4. Avoid inventing information when relevant context is unavailable.
5. Return source document/page information.

## 🎯 Future Improvements

- Hybrid search
- Reranking models
- OCR for scanned PDFs
- Japanese-specific retrieval evaluation
- Conversation memory
- Streaming responses
- Authentication
- AWS deployment
- Automated CI/CD
- Advanced RAG evaluation with faithfulness and context-relevance metrics

## 👨‍💻 Skills Demonstrated

This project demonstrates practical experience with:

**Python • Generative AI • LLMs • RAG • LangGraph • LangChain • Vector Databases • Semantic Search • FastAPI • Streamlit • Docker • Prompt Engineering • AI Evaluation • Multilingual NLP**

## 📌 Portfolio Project

Built as an end-to-end Generative AI project demonstrating how LLM applications can retrieve information from enterprise documents and generate grounded multilingual responses.
