from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from typing import List, Dict, Optional, Any
import uuid
from app.core.config import settings
from app.retrieval.embeddings import embedding_service


class VectorStore:
    TEXT_COLLECTION = "text_chunks"
    IMAGE_COLLECTION = "page_images"

    def __init__(self):
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self._ensure_collections()

    def _ensure_collections(self):
        """Create collections if they don't exist"""
        # Text chunks collection
        if not self.client.collection_exists(self.TEXT_COLLECTION):
            self.client.create_collection(
                collection_name=self.TEXT_COLLECTION,
                vectors_config=VectorParams(
                    size=embedding_service.text_embedding_dim,
                    distance=Distance.COSINE,
                ),
            )
        
        # Page images collection (placeholder)
        if not self.client.collection_exists(self.IMAGE_COLLECTION):
            self.client.create_collection(
                collection_name=self.IMAGE_COLLECTION,
                vectors_config=VectorParams(
                    size=1280,  # Placeholder dimension
                    distance=Distance.COSINE,
                ),
            )

    def add_text_chunks(
        self,
        chunks: List[Dict[str, Any]],
        filing_id: str,
    ):
        """Add text chunks to vector store"""
        if not chunks:
            return
        
        texts = [chunk["content"] for chunk in chunks]
        embeddings = embedding_service.embed_texts(texts)
        
        points = [
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding.tolist(),
                payload={
                    "filing_id": str(filing_id),
                    "chunk_index": chunk["chunk_index"],
                    "content": chunk["content"],
                    "section": chunk.get("section"),
                    "page_number": chunk.get("page_number"),
                },
            )
            for embedding, chunk in zip(embeddings, chunks)
        ]
        
        self.client.upsert(collection_name=self.TEXT_COLLECTION, points=points)

    def search_text_chunks(
        self,
        query: str,
        filing_id: Optional[str] = None,
        top_k: int = 5,
    ) -> List[Dict]:
        """Search for similar text chunks"""
        query_vector = embedding_service.embed_text(query)
        
        filter_ = None
        if filing_id:
            filter_ = {"must": [{"key": "filing_id", "match": {"value": str(filing_id)}}]}
        
        results = self.client.search(
            collection_name=self.TEXT_COLLECTION,
            query_vector=query_vector.tolist(),
            query_filter=filter_,
            limit=top_k,
        )
        
        return [
            {
                "type": "text",
                "content": hit.payload["content"],
                "score": hit.score,
                "filing_id": hit.payload["filing_id"],
                "chunk_index": hit.payload["chunk_index"],
                "section": hit.payload.get("section"),
                "page_number": hit.payload.get("page_number"),
            }
            for hit in results
        ]

    def add_page_images(self, images: List[Dict], filing_id: str):
        """Placeholder for adding page images"""
        pass

    def search_page_images(
        self,
        query: str,
        filing_id: Optional[str] = None,
        top_k: int = 3,
    ) -> List[Dict]:
        """Placeholder for searching page images"""
        return []


vector_store = VectorStore()
