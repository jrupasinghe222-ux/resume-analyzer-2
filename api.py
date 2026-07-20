"""
Resume Analyzer API.

Provides an endpoint for comparing a resume PDF against
a job description using semantic similarity.
"""

import os
import tempfile

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from app.predictor import calculate_similarity


app = FastAPI(
    title="Resume Analyzer API",
    description="Semantic resume matching using sentence embeddings.",
    version="1.0.0",
)


@app.post("/predict")
def predict(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
) -> dict:
    """
    Calculate the semantic similarity between a resume and a
    job description.

    Args:
        resume: Uploaded resume PDF.

        job_description: Job description text.

    Returns:
        Dictionary containing the similarity score.

    Raises:
        HTTPException: If the request is invalid or prediction fails.
    """

    # Validate uploaded file type.
    if resume.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # Validate job description.
    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    temp_path = None

    try:
        # Save the uploaded PDF 
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(resume.file.read())
            temp_path = temp_file.name

        similarity = calculate_similarity(
            temp_path,
            job_description
        )

        return {
            "match_score": similarity
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        ) from error

    finally:
        # Remove the temporary file.
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)