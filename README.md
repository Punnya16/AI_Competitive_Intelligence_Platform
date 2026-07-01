# 📊 AI Competitive Intelligence Platform

An AI-powered Competitive Intelligence Platform that transforms PDFs, websites, and company news into actionable business insights using Retrieval-Augmented Generation (RAG).

🔗 **Live Demo:** https://aicompetitiveintelligenceplatform.streamlit.app/

---

## Overview

Businesses generate enormous amounts of reports, news articles, and market research documents. Extracting meaningful insights manually is time-consuming and inefficient.

This platform automates the entire workflow by combining document processing, semantic search, Retrieval-Augmented Generation (RAG), and AI-powered reporting.

Users can:

- Upload PDF reports
- Analyze company websites
- Collect Google News articles
- Perform semantic search using vector embeddings
- Ask questions using AI
- Generate professional market intelligence reports
- Export reports as PDF
- Perform competitor and sentiment analysis

---

# Key Features

### 📥 Document Processing

- Upload multiple PDF reports
- Extract website content from URLs
- Collect live company news
- Automatic document chunking
- Vector indexing using ChromaDB

---

### 🤖 AI Market Intelligence Assistant

- Retrieval-Augmented Generation (RAG)
- Semantic document retrieval
- Context-aware AI responses
- Source attribution
- Powered by Google Gemini

---

### 📈 Market Analytics

- Sentiment Analysis
- Topic Extraction
- Competitor Mention Analysis
- Interactive Plotly Visualizations
- Business Metrics Dashboard

---

### 📄 AI Report Generator

Generate professional reports including:

- Executive Summary
- Market Trends
- Competitor Analysis
- Business Risks
- Opportunities
- Strategic Recommendations

Reports can be exported as PDF.

---

### 📚 Document Management

- View uploaded documents
- Preview extracted content
- Delete individual documents
- Automatically removes associated vector embeddings

---

#  Tech Stack

| Category | Technologies |
|-----------|-------------|
| Language | Python |
| Framework | Streamlit |
| LLM | Google Gemini |
| AI Framework | LangChain |
| Vector Database | ChromaDB |
| Embeddings | all-MiniLM-L6-v2 |
| Database | SQLite |
| NLP | TextBlob, KeyBERT |
| Data Visualization | Plotly |
| PDF Processing | PyPDF |
| Report Generation | ReportLab |

---

#  Architecture

```
                 PDFs / URLs / News
                        │
                        ▼
               Text Extraction
                        │
                        ▼
                 Document Chunking
                        │
                        ▼
             Embedding Generation
          (all-MiniLM-L6-v2)
                        │
                        ▼
                 ChromaDB Storage
                        │
                        ▼
              Semantic Retrieval
                        │
                        ▼
                 LangChain RAG
                        │
                        ▼
                Google Gemini
                        │
                        ▼
       AI Answers & Market Intelligence
```

---

# 📸 Application Screenshots

## Home

![Home](images/1dashboard.png)
![Upload](images/2uploaddocs.png)

---

## Analytics Dashboard

![Analytics](images/3sentiment.png)
![Sentiment](images/4sentimentpie.png)
![Sources](images/5source.png)
![Sources](images/6.png)
![Sources](images/7.png)
---

## AI Assistant

![AI Assistant](images/8aiassitant.png)
![AI Assistant](images/9.png)

---

## AI Report Generator

![Report](images/10report.png)
![Download_Report](images/11.png)

---

## Document Management

![Documents](images/12docmanage.png)
![Documents](images/13.png)

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/Punnya16/AI_Competitive_Intelligence_Platform.git

cd AI_Competitive_Intelligence_Platform
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create

```
.streamlit/secrets.toml
```

Add

```toml
GOOGLE_API_KEY="YOUR_API_KEY"
```

---

# ▶ Run the Application

```bash
streamlit run app.py
```

---

# 📂 Project Structure

```
AI_Competitive_Intelligence_Platform/

├── analysis/
├── database/
├── exports/
├── llm/
├── rag/
├── reports/
├── ui/
├── utils/
├── vectorstore/

├── app.py
├── requirements.txt
└── README.md
```

---

# Future Improvements

- User authentication
- Multi-user document storage
- Cloud vector database
- Dashboard customization
- Real-time market monitoring
- Scheduled report generation

---

# Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- LangChain Pipelines
- Google Gemini Integration
- Semantic Search
- Vector Databases
- Embedding Models
- Streamlit Application Development
- Data Visualization
- NLP
- SQLite
- ChromaDB
- Prompt Engineering
- AI-powered Report Generation

---

# Contact

**Punnya Bhatnagar**

LinkedIn: *linkedin.com/in/punnya-bhatnagar-5328481aa*
