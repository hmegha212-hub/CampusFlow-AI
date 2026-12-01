\# 🎓 CampusFlow AI

\### Your Intelligent Multi-Agent College Assistant



CampusFlow AI is a GenAI-powered college assistant that helps students access important college information through an intelligent multi-agent system.



\## 🚀 Key Features



\- 🤖 Multi-Agent AI Architecture

\- 📚 Smart Examination Assistant

\- 📅 AI Study Planner with Priority Management

\- 💰 Fee \& Deadline Tracking

\- 🎯 Internship Information Assistant

\- 🎉 College Holiday Information

\- 📂 PDF and TXT Document Management

\- 🔍 Retrieval-Augmented Generation (RAG)

\- 💬 Context-Aware Question Answering

\- 📖 Source Document Retrieval



\## 🧠 Technologies Used



\- Python

\- Streamlit

\- Ollama

\- Qwen 2.5

\- Nomic Embeddings

\- ChromaDB

\- Retrieval-Augmented Generation (RAG)

\- PyMuPDF



\## 🏗️ System Architecture



1\. Student enters a query.

2\. Coordinator classifies the query.

3\. Relevant specialized agent is selected.

4\. RAG retrieves relevant college documents.

5\. AI generates a contextual response.

6\. The answer and source documents are displayed.



\## 📂 Project Structure



CampusFlow\_AI/

│

├── agents/

│   ├── coordinator.py

│   ├── exam\_agent.py

│   ├── fees\_agent.py

│   └── internship\_agent.py

│

├── app/

├── data/

├── documents/

├── app.py

└── README.md



\## ⚙️ Installation



Install dependencies:



pip install streamlit chromadb requests pymupdf



Install Ollama and download models:



ollama pull qwen2.5:1.5b



ollama pull nomic-embed-text



Run the application:



streamlit run app.py



\## 🎯 Project Objective



To simplify student access to college information using Generative AI, multi-agent coordination, and document-based intelligent question answering.



\## 👩‍💻 Developed As



Third-Year Engineering Project

