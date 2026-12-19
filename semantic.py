import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

DATA_FILE = Path(__file__).parent / "lm358.json"
MODEL_NAME = "all-MiniLM-L6-v2"


class SemanticPinSearch:
    def __init__(self, path=DATA_FILE):
        with open(path) as f:
            data = json.load(f)
        self.pins = data["pins"]
        self.model = SentenceTransformer(MODEL_NAME)

        # One sentence per pin: this is the "document" we search over
        self.texts = [
            f"{data['component']} pin {p['number']}: {p['name']} - {p['description']}"
            for p in self.pins
        ]
        # Embed every pin once, up front
        self.vectors = self.model.encode(self.texts, normalize_embeddings=True)

    def search(self, question, k=3):
        q = self.model.encode([question], normalize_embeddings=True)[0]
        scores = self.vectors @ q            # cosine similarity (vectors are normalized)
        best = np.argsort(scores)[::-1][:k]  # indices of the top-k highest scores
        return [(self.pins[i], float(scores[i])) for i in best]
