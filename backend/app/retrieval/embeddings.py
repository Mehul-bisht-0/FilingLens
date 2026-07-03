from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np


class EmbeddingService:
    def __init__(self):
        # Use BGE-large for text embeddings
        self.text_embedder = SentenceTransformer("BAAI/bge-large-en-v1.5")
        # For multimodal, we'd use something like ColQwen2, but this is a placeholder
        # self.image_embedder = None

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for a list of texts"""
        return self.text_embedder.encode(texts, normalize_embeddings=True)

    def embed_text(self, text: str) -> np.ndarray:
        """Generate embedding for a single text"""
        return self.embed_texts([text])[0]

    @property
    def text_embedding_dim(self) -> int:
        return self.text_embedder.get_sentence_embedding_dimension()


embedding_service = EmbeddingService()
