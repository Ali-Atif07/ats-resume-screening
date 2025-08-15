from sentence_transformers import SentenceTransformer

def load_model():
    """Load and return the transformer model."""
    return SentenceTransformer("all-MiniLM-L6-v2")
