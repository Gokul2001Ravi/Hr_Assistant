import os
import pandas as pd
import faiss
import numpy as np
import pickle
from backend.services.embeddings import get_text_embedding

EMPLOYEE_CSV = os.path.join(os.path.dirname(__file__),"..", "data", "employee_dataset.csv")
VECTOR_STORE_FILE = os.path.join(os.path.dirname(__file__), "vector_store.pkl")

def create_employee_embeddings():
    """
    Reads employee CSV, generates embeddings, and stores them in FAISS + pickle.
    """
    # 1️⃣ Read CSV
    df = pd.read_csv(EMPLOYEE_CSV)
    
    embeddings = []
    employee_data = []

    # 2️⃣ Generate embeddings for each employee
    for _, row in df.iterrows():
        # Combine relevant fields for embedding
        text = f"{row['name']} skills: {row['skills']} projects: {row['projects']} experience: {row['experience_years']} years"
        vec = get_text_embedding(text)
        
        if vec:
            embeddings.append(vec)
            employee_data.append(row.to_dict())
        else:
            print(f"⚠️ Skipped embedding for {row['name']}")

    # 3️⃣ Convert to FAISS index
    dimension = len(embeddings[0])
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))

    # 4️⃣ Save index + employee_data
    with open(VECTOR_STORE_FILE, "wb") as f:
        pickle.dump({"index": index, "employee_data": employee_data}, f)

    print(f"✅ Created embeddings for {len(employee_data)} employees")




def query_employee_embeddings(query: str, top_k: int = 3):
    """
    Given a user query, return top_k most similar employees from the vector store.
    """
    # 1️⃣ Load saved vector store
    with open(VECTOR_STORE_FILE, "rb") as f:
        data = pickle.load(f)
    index = data["index"]
    employee_data = data["employee_data"]

    # 2️⃣ Generate embedding for user query
    query_vec = get_text_embedding(query)
    if query_vec is None:
        print("❌ Failed to generate embedding for query")
        return []

    # 3️⃣ Search FAISS index
    query_vec = np.array([query_vec]).astype('float32')
    distances, indices = index.search(query_vec, top_k)

    # 4️⃣ Retrieve employee info
    results = []
    for idx in indices[0]:
        results.append(employee_data[idx])

    return results



