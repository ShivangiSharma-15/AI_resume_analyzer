import faiss
import numpy as np
from app.rag.embedder import get_embedding

class VectorStore:
    def __init__(self, texts):
        self.texts = texts
        
        embeddings = get_embedding(texts)
        self.embeddings = np.array(embeddings).astype("float32")

        dim = self.embeddings.shape[1]

        # Create FAISS index
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(self.embeddings)

    def search(self, query, k=3):
        q_embed = np.array(get_embedding([query])).astype("float32")

        distances, indices = self.index.search(q_embed, k)

        results = [self.texts[i] for i in indices[0]]
        return results