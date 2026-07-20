# Resume Analyzer

A Natural Language Processing (NLP) application that compares a resume with a job description using sentence embeddings and cosine similarity.

The application extracts text from a PDF resume, converts both the resume and job description into semantic embeddings using a pre-trained Sentence Transformer model, and calculates a similarity score representing how well the resume matches the job description.

## Features

- Extract text from PDF resumes
- Generate semantic embeddings using Sentence Transformers
- Calculate cosine similarity between resume and job description
- Interactive Streamlit web interface
- FastAPI endpoint for programmatic access
- Modular project structure with separation of responsibilities

## Technologies Used

- Python
- Streamlit
- FastAPI
- PyMuPDF
- Sentence Transformers
- scikit-learn
- NumPy

## How It Works

1. Upload a resume PDF.
2. Enter a job description.
3. Extract text from the PDF.
4. Generate semantic embeddings for both documents.
5. Compute cosine similarity.
6. Display the similarity score.

## Running the Project

### 1. Clone the repository

```bash
git clone <repository-url>
cd resume-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows

```powershell
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Streamlit App

```bash
streamlit run streamlit_app.py
```

## Running the FastAPI Server

```bash
uvicorn api:app --reload
```

## API Endpoint

### POST `/predict`

Accepts

- Resume PDF
- Job description

Returns

```json
{
    "match_score": 0.8237
}
```
## Streamlit UI

### Input
<img width="1032" height="732" alt="image" src="https://github.com/user-attachments/assets/54fb3ae7-0dc2-421c-8cae-8bd98571b23e" />

### Result
<img width="962" height="741" alt="image" src="https://github.com/user-attachments/assets/75aec374-aaa4-48d5-b6f0-5b2c7941197b" />
