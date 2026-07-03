from langfuse import Langfuse
from langfuse.decorators import observe
from app.core.config import settings

# Initialize Langfuse
langfuse = None
if settings.LANGFUSE_SECRET_KEY and settings.LANGFUSE_PUBLIC_KEY:
    try:
        langfuse = Langfuse(
            secret_key=settings.LANGFUSE_SECRET_KEY,
            public_key=settings.LANGFUSE_PUBLIC_KEY,
            host=settings.LANGFUSE_HOST,
        )
        print("✅ Langfuse initialized successfully")
    except Exception as e:
        print(f"⚠️  Failed to initialize Langfuse: {e}")

__all__ = ["langfuse", "observe"]
