import requests
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
# --------------------------------
# Create embedding using Ollama
# --------------------------------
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

# --------------------------------
# Read jsons.json
# --------------------------------
with open("jsons.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# --------------------------------
# Create DataFrame
# --------------------------------
df = pd.DataFrame(data["chunks"])
print("\nOriginal DataFrame:")
print(df)

# --------------------------------
# Create embeddings ONLY for text
# --------------------------------
df["embedding"] = df["text"].apply(create_embedding)

# --------------------------------
# Display DataFrame
# --------------------------------
print("\nDataFrame with embeddings:")
print(df)

# --------------------------------
# Save DataFrame as JSON
# --------------------------------
df.to_json(
    "jsons_with_embeddings.json",
    orient="records",
    indent=4
)
print("\n================================")
print("Embeddings created successfully!")
print("Saved as: jsons_with_embeddings.json")
print("================================")

incoming_query = input("ask a question - ")
question_embedding = create_embedding(incoming_query)

similarities = cosine_similarity(np.vstack(df["embedding"]),[question_embedding]).flatten()
print(similarities)
top_result = 3
max_idx = similarities.argsort()[::-1][0:top_result]
print(max_idx)
new_df= df.loc[max_idx]
print(new_df[["audio_file","chunk_id","text"]])
