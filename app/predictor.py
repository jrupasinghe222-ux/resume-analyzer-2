"""
Predictor Module

Provides functionality for calculating the semantic similarity
between a resume and a job description.
"""

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.pdf_reader import pdf_to_text

model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_similarity(resume_path: str, job_description: str) -> float:
    """
    Calculate semantic similarity between a resume and job description.

    Args:
        resume_path: Path to the resume PDF.
        job_description: Job description text.

    Returns:
        Cosine similarity score between the resume and
        the job description.

    Raises:
        RuntimeError:
            If the similarity score could not be calculated.

    """

    try:
        # Extract the text from the resume PDF
        resume_text = pdf_to_text(resume_path)

        # Generate embeddings
        resume_embedding = model.encode(resume_text)
        job_embedding = model.encode(job_description)

        # Calculate cosine similarity
        similarity = cosine_similarity([resume_embedding],[job_embedding])[0][0]

        return round(float(similarity),4)

    except Exception as error:
        raise RuntimeError(f"Failed to calculate similarity: {error}") from error