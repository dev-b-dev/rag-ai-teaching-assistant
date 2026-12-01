import requests
import json


# -----------------------------
# Create embedding using Ollama
# -----------------------------
def create_embedding(text):

    r = requests.post(
        "http://localhost:11434/api/embeddings",
        json={
            "model": "bge-m3",
            "prompt": text
        }
    )

    r.raise_for_status()

    embedding = r.json()["embedding"]

    print("First 5 values:", embedding[:5])

    return embedding


# -----------------------------
# Read jsons.json
# -----------------------------
with open("jsons.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# -----------------------------
# Process every chunk
# -----------------------------
for chunk in data["chunks"]:

    print(f"\nProcessing chunk {chunk['chunk_id']}...")

    # Take ONLY the text
    text = chunk["text"]

    print("Text:")
    print(text)

    # Create embedding from text
    embedding = create_embedding(text)

    # Store embedding inside the same chunk
    chunk["embedding"] = embedding


# -----------------------------
# Save the new JSON
# -----------------------------
with open("jsons_with_embeddings.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)


print("\n================================")
print("All embeddings created!")
print("Saved as: jsons_with_embeddings.json")
print("================================")