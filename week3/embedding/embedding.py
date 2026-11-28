
import numpy as np
from sentence_transformers import SentenceTransformer

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

# Load embedding model (384 dimensions)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

t1 = "traffic"
t2 = "交通"  # Chinese: traffic / transportation  

v1 = model.encode(t1)
v2 = model.encode(t2)

similarity = cosine_similarity(v1, v2)
print("Cosine similarity:", similarity)
