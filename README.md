AI Resume Analyzer (RAG-Based)

An end-to-end AI system that analyzes resumes, matches them with relevant job roles, and generates personalized improvement suggestions using a Retrieval-Augmented Generation (RAG) pipeline.

 Overview

This project simulates a real-world AI application where user input (resume) is processed, relevant context is retrieved, and an LLM generates meaningful feedback.

It is designed to demonstrate **how modern AI systems combine retrieval + generation**, rather than relying only on a language model.

Architecture

The system follows a 3-stage pipeline:
 1. Resume Parsing

* Accepts PDF and DOCX files
* Extracts raw text using parsing utilities
* Handles edge cases like empty or unreadable files

2. Retrieval (FAISS Vector DB)

* Job descriptions are converted into embeddings
* Stored in a FAISS vector index
* Semantic similarity search retrieves top matching roles

 3. Generation (LLM)

* Combines resume + retrieved job roles
* Uses OpenAI API to generate contextual feedback
* Includes fallback logic when API is unavailable



 Workflow

1. Upload resume via API
2. Extract text from file
3. Convert text into embeddings
4. Retrieve relevant job descriptions using FAISS
5. Generate AI-based analysis and suggestions


Tech Stack

* **Backend:** FastAPI
* **AI/ML:** OpenAI API, Sentence Transformers
* **Vector Database:** FAISS
* **File Processing:** PyPDF, python-docx
* **Language:** Python



Project Structure


AI-Resume-Analyzer/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── rag/
│   │   ├── pipeline.py
│   │   ├── vector_store.py
│   │   ├── embedder.py
│   ├── llm/
│   │   └── llm_client.py
│   ├── utils/
│   │   └── parser.py
│
├── data/
│   └── jobs.txt
│
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup & Installation

```bash
# Clone repo
git clone <your-repo-link>

# Navigate to project
cd AI-Resume-Analyzer

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in root:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 API Usage

### Endpoint:

```
POST /analyze
```

### Input:

* Upload resume file (PDF/DOCX)

### Output:

```json
{
  "analysis": "AI-generated resume feedback and job match insights"
}
```

---

##  Challenges & Solutions

* **API Quota Limits:**
  Implemented fallback logic to ensure system works without LLM.

* **File Parsing Issues:**
  Handled multiple formats and empty text extraction cases.

* **Dependency Conflicts:**
  Resolved package compatibility issues (FAISS, sklearn).

---

##  Future Improvements

* Add persistent vector DB (ChromaDB)
* Improve embedding quality
* Deploy on cloud (Render / AWS)
* Add frontend UI for better UX

---

##  Key Learnings

* Built a complete RAG pipeline from scratch
* Understood how retrieval improves LLM output
* Learned handling real-world issues like API limits and parsing failures

---

## Author

Shivangi Sharma
B.Tech CSE | AI & Data Enthusiast
