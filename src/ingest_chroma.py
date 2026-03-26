import os
import pandas as pd
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

def ingest():
    # Path to CSV
    csv_path = "data/sme_finance.csv"
    df = pd.read_csv(csv_path)

    # Create embeddings model
    embedder = SentenceTransformer("all-MiniLM-L6-v2")

    # Convert each row into a text chunk
    documents = []
    ids = []

    for idx, row in df.iterrows():
        text = (
            f"Month: {row['Month']}, "
            f"Sales: {row['Sales (INR)']}, "
            f"Expenses: {row['Expenses (INR)']}, "
            f"Customers: {row['Customers']}, "
            f"Inventory Cost: {row['Inventory Cost (INR)']}, "
            f"Marketing Spend: {row['Marketing Spend (INR)']}"
        )
        documents.append(text)
        ids.append(f"row-{idx}")

    # NEW Chroma client
    client = chromadb.PersistentClient(path="chroma_store")

    # Create / get collection
    collection = client.get_or_create_collection(
        name="sme_data",
        metadata={"hnsw:space": "cosine"}  # distance metric
    )

    # Generate embeddings
    embeddings = embedder.encode(documents).tolist()

    # Add to Chroma
    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=documents
    )

    print("Data ingested successfully into NEW ChromaDB.")

if __name__ == "__main__":
    ingest()
