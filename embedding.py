from sentence_transformers import SentenceTransformer

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!")

def get_embedding(text):
    embedding = model.encode(text)
    return embedding


# TEST CODE
sample_text = "Python developer with experience in FastAPI and Azure"

vector = get_embedding(sample_text)

print("Embedding vector length:", len(vector))
print("First 10 values:", vector[:10])