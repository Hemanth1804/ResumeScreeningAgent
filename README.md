# 🤖 Resume Screening Agent

## Overview
Ranks candidate resumes based on a job description using embedding-based semantic similarity.

## Features
- Supports PDF, DOCX, and text resumes
- Semantic matching using transformer embeddings
- Produces % matching scores
- Reviewer-friendly UI via Streamlit

## Tech Stack
- **AI Model:** all-MiniLM-L6-v2 (Sentence-Transformers)
- **Vector DB:** ChromaDB (optional for future enhancement)
- **UI:** Streamlit
- **Language:** Python 3.10+

## Run Locally
1. Activate environment:
```bash
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
