import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """Generate normalized text embeddings using Sentence Transformers."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.model = None

    def _load_model(self):
        """Load the embedding model only when required."""
        if self.model is None:
            self.model = SentenceTransformer(self.model_name)

    def embed_texts(self, texts: list[str]) -> np.ndarray:
        """
        Convert text into normalized numerical vectors.

        Returns:
            NumPy array containing one embedding per input text.
        """
        if not texts:
            raise ValueError("Text list cannot be empty.")

        if any(not isinstance(text, str) or not text.strip() for text in texts):
            raise ValueError("All texts must be non-empty strings.")

        self._load_model()

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False,
        )

        return np.asarray(embeddings, dtype=np.float32)