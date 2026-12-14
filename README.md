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

> Screenshots were captured with a sample corpus of 15 electric-vehicle market sources (reports, web pages and news) to show the interface populated.

## Ingest

Add PDF reports, web pages and Google News coverage for a tracked company. The panel on the right explains each stage of the indexing pipeline, and the header shows the live composition of the corpus.

![Ingest](images/ingest.png)

---

## Analytics

Headline sentiment indicators, sentiment by source type, recurring themes with term frequency, competitor visibility and a per-source sentiment table.

![Analytics](images/analytics.png)

---

## Ask the analyst

A RAG-powered Q&A workspace. Answers are grounded in the corpus and list the sources used; the conversation stays on screen for the session.

![Ask the analyst](images/ask_the_analyst.png)

---

## Briefing report

Generates a seven-section market intelligence brief for the tracked company and keeps it on screen, ready to download as PDF.

![Briefing report](images/briefing_report.png)

---

## Library

Search and filter every source, preview extracted text, and permanently remove a source from both SQLite and the ChromaDB index.

![Library](images/library.png)

---

# 🎨 Interface Design

The UI is designed to read like a professional intelligence workspace rather than a default Streamlit app.

- **Dark analyst theme** defined in `.streamlit/config.toml` (ink-navy base, cobalt for actions, brass for highlights, dedicated sentiment colours)
- **IBM Plex Sans / Plex Sans Condensed** bundled in `static/fonts` (SIL Open Font License), so typography renders the same locally and on Streamlit Cloud
- **Platform header** with the tracked company, Gemini connection status and a corpus composition ribbon
- **Consistent charts**: all Plotly figures share one theme via `ui/components.py`
- **Clear empty states** that tell you what to do next on every workspace
- Shared helpers and styling live in `ui/components.py` and `ui/style.css`

---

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
├── static/fonts/        # bundled IBM Plex fonts
├── .streamlit/
│   └── config.toml      # theme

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
