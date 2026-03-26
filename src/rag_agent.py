# src/rag_agent.py

import chromadb
from sentence_transformers import SentenceTransformer
from langchain_ollama import OllamaLLM


# Connect to NEW ChromaDB API
def _get_chroma_collection(persist_dir, collection_name):
    client = chromadb.PersistentClient(path=persist_dir)
    return client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}   # cosine similarity
    )


# Normalize month formats
def normalize_question(text: str):
    text = text.lower()

    replacements = {
        "january 2023": "jan-23",
        "february 2023": "feb-23",
        "march 2023": "mar-23",
        "april 2023": "apr-23",
        "may 2023": "may-23",
        "june 2023": "jun-23",
        "july 2023": "jul-23",
        "august 2023": "aug-23",
        "september 2023": "sep-23",
        "october 2023": "oct-23"
    }

    for k, v in replacements.items():
        if k in text:
            return v

    return text


class SimpleRAGAgent:
    def __init__(self, persist_dir="chroma_store", collection_name="sme_data"):
        # Embedding model
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        # Vector DB collection
        self.col = _get_chroma_collection(persist_dir, collection_name)

    def query(self, text, k=3):
        embedding = self.embedder.encode([text]).tolist()[0]
        return self.col.query(query_embeddings=[embedding], n_results=k)

    def run(self, question):
        # Normalize question (May 2023 → May-23)
        processed_q = normalize_question(question)

        results = self.query(processed_q, k=3)

        if "documents" not in results or not results["documents"][0]:
            return "No relevant business data found."

        # Combine retrieved context
        context = "\n".join(results["documents"][0])

                # Ask model using Ollama
        llm = OllamaLLM(model="phi3")

        prompt = f"""
        You are an SME Business Insights AI Assistant.

        Use ONLY the following financial data context to answer the question.

        ======================
        CONTEXT:
        {context}
        ======================

        QUESTION:
        {question}

        Provide a short and accurate business insight.
        """

        response = llm.invoke(prompt)
        return response

       