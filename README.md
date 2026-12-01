# 🎓 CampusFlow AI
### Your Intelligent Multi-Agent College Assistant

CampusFlow AI is a Generative AI-powered college assistant designed to help students access important college information through an intelligent multi-agent system.

## 🚀 Key Features

- 🤖 Multi-Agent AI Architecture
- 📚 Smart Examination Assistant
- 📅 AI Study Planner with Smart Priority Management
- 💰 Fee and Deadline Tracker
- 🎯 Internship Information Assistant
- 🎉 College Holiday Information
- 📂 PDF and TXT Document Management
- 🔍 Retrieval-Augmented Generation (RAG)
- 💬 Context-Aware Question Answering
- 📖 Source Document Retrieval

## 🧠 Technologies Used

- Python
- Streamlit
- Generative AI
- Ollama
- Qwen 2.5
- Nomic Embeddings
- ChromaDB
- PyMuPDF

## 🏗️ System Architecture

1. Student enters a query.
2. Coordinator classifies the query.
3. Relevant specialized agent is selected.
4. RAG retrieves relevant information from uploaded college documents.
5. AI generates a contextual response.
6. Answer and source documents are displayed.

## 📂 Project Modules

| Module | Function |
|---|---|
| Exam Agent | Examination information and timetable |
| Fees Agent | Fee deadlines and payment information |
| Internship Agent | Internship notifications |
| General Coordinator | Query classification and routing |
| Study Planner | Subject-wise preparation priorities |
| RAG System | Document retrieval and context generation |

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/hmegha212-hub/CampusFlow-AI.git
cd CampusFlow-AI/CampusFlow_AI
```

### 2. Install Dependencies

```bash
pip install streamlit chromadb requests pymupdf
```

### 3. Install Ollama Models

```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
```

### 4. Run Application

```bash
streamlit run app.py
```

Make sure Ollama is running before starting the application.

## 🎯 Project Objective

To simplify student access to college information using Generative AI, multi-agent coordination, and document-based intelligent question answering.

## 👩‍💻 Developed By

**Megha Hedgapure**

Third-Year Computer Science Engineering Student

## ⭐ Project

CampusFlow AI – Intelligent Multi-Agent College Assistant
