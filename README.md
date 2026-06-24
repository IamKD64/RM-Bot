# RM Bot – AI Resume Screening & Candidate Evaluation System

## Overview

RM Bot is an AI-powered Resume Screening and Candidate Evaluation system designed to streamline the recruitment process by automatically analyzing resumes against job descriptions.

The application leverages Large Language Models (LLMs), semantic search, and ATS-style evaluation techniques to assess candidate suitability, identify skill gaps, generate hiring insights, and assist recruiters in making data-driven hiring decisions.

---

## Features

### Resume Analysis

* Upload candidate resumes (PDF/DOCX)
* Extract candidate information automatically
* Parse skills, experience, and qualifications

### Job Description Analysis

* Upload job descriptions
* Extract required skills and qualifications
* Generate structured job requirements

### ATS Scoring

* Calculate candidate-job match percentage
* Evaluate resume relevance
* Generate compatibility scores

### Skill Gap Analysis

* Identify matching skills
* Highlight missing skills
* Provide improvement recommendations

### AI Candidate Evaluation

* Generate recruiter-friendly summaries
* Assess candidate suitability
* Explain scoring decisions

### Interview Question Generation

* Generate technical interview questions
* Generate behavioral interview questions
* Create role-specific assessments

---

## System Architecture

```text
                Job Description
                        │
                        ▼
               Skill Extraction
                        │
                        ▼
Resume ─────► Resume Parser
                        │
                        ▼
               Candidate Profile
                        │
                        ▼
                ATS Evaluation
                        │
                        ▼
               Skill Matching
                        │
                        ▼
               AI Reasoning Layer
                        │
                        ▼
          Candidate Evaluation Report
                        │
                        ▼
          Interview Question Generator
```

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI & LLM

* Groq API
* Llama 3.1 8B Instant

### Frameworks

* LangChain

### Vector Database

* ChromaDB

### Embeddings

* HuggingFace Embeddings

### Document Processing

* PyPDF
* Python-Docx

---

## Project Structure

```text
RM-Bot/
│
├── config/
│   └── settings.py
│
├── data/
│   ├── resumes/
│   ├── job_descriptions/
│   └── processed/
│
├── modules/
│   ├── embeddings/
│   ├── job_matching/
│   │   ├── ats_score.py
│   │   ├── matcher.py
│   │   ├── reasoning.py
│   │   └── skill_extractor.py
│   │
│   └── vectordb/
│       └── chroma_store.py
│
├── utils/
│   └── file_loader.py
│
├── outputs/
│
├── rmapp.py
├── requirements.txt
├── README.md
└── .env
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/IamKD64/RM-Bot.git

cd RM-Bot
```

### Create Virtual Environment

```bash
python -m venv rm_env
```

### Activate Environment

Windows:

```bash
rm_env\Scripts\activate
```

Linux/Mac:

```bash
source rm_env/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Application

```bash
streamlit run rmapp.py
```

The application will launch in your browser.

---

## Example Workflow

### Input

**Job Description**

```text
Data Scientist

Required Skills:
- Python
- SQL
- Machine Learning
- Deep Learning
```

**Resume**

```text
Skills:
- Python
- SQL
- Machine Learning
- Power BI
```

### Output

```text
ATS Score: 75%

Matched Skills:
✔ Python
✔ SQL
✔ Machine Learning

Missing Skills:
✘ Deep Learning

Evaluation:
Candidate demonstrates strong analytical and programming capabilities but lacks experience in Deep Learning technologies.
```

---

## Use Cases

* Recruitment Agencies
* Talent Acquisition Teams
* HR Departments
* Hiring Managers
* Campus Recruitment Programs

---

## Future Enhancements

* Multi-resume ranking
* Candidate comparison dashboard
* Resume recommendation engine
* Recruiter analytics
* Automated shortlisting
* Email workflow integration
* Multi-job evaluation support

---

## Author

**Dhanushkumar K**

AI Engineer | Generative AI | RAG Systems | Intelligent Automation

GitHub: https://github.com/IamKD64

