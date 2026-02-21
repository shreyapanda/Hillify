\# 🏔 Hillify – Intelligent Travel Planning System for Uttarakhand



Hillify is a route-aware AI-powered travel planning system designed to generate realistic and structured itineraries for Uttarakhand.  

The system integrates Retrieval-Augmented Generation (RAG) with local Large Language Model (LLM) inference to ensure geographically accurate and logically structured travel plans.



---



\## 🚀 Project Overview



Hillify combines modern AI architecture with full-stack development to deliver intelligent itinerary generation.



The system:



\- Interprets user travel queries

\- Identifies destination and duration

\- Applies route-based geographic constraints

\- Retrieves contextual knowledge using vector search

\- Generates structured itineraries using a local LLM

\- Validates outputs through rule-based guardrails



The entire pipeline runs locally using \*\*Mistral via Ollama\*\*, ensuring privacy and deployment flexibility.



---



\## 🧠 System Architecture



User Query  

↓  

Intent \& Destination Extraction  

↓  

Route Intelligence Graph  

↓  

FAISS Vector Retrieval (RAG)  

↓  

Mistral LLM (via Ollama)  

↓  

Guardrail Validation  

↓  

Structured Multi-Day Travel Plan  



---



\## 🌍 Core Features



\- Route-aware itinerary generation

\- Gateway city intelligence (e.g., Haldwani, Dehradun)

\- Logical multi-day travel allocation

\- FAISS-based contextual retrieval

\- Guardrail enforcement to reduce hallucinations

\- Structured formatting of outputs

\- Fully local LLM execution (no external API dependency)

\- Scalable architecture for future cloud integration



---



\## 🛠 Technology Stack



\### Backend

\- FastAPI

\- Python

\- FAISS (Vector Search)

\- HuggingFace Embeddings

\- Ollama (Local LLM Runtime)

\- Mistral Model



\### Frontend

\- React

\- Vite



\### AI Architecture

\- Retrieval-Augmented Generation (RAG)

\- Prompt Engineering

\- Route Graph Logic

\- Guardrail-Based Validation



---



\## ⚙ Installation Guide



\### 1️⃣ Clone Repository



```bash

git clone https://github.com/shreyapanda/Hillify.git

cd Hillify

