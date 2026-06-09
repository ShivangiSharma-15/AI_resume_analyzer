class VectorStore:
    def __init__(self, texts):
        self.texts = texts

    def search(self, query, k=3):
        return self.texts[:k]