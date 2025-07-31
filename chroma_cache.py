import os

import chromadb

from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction



class Cache:

    def __init__(self):


        self.chroma_client = chromadb.PersistentClient(path="./chroma_cache")

        self.embedding_func = OpenAIEmbeddingFunction(api_key=os.getenv("OPENAI_API_KEY"))
        self.review_collection = self.chroma_client.get_or_create_collection(
            name="cache",
            embedding_function=self.embedding_func
        )


    def semantic_lookup(self, title: str):
        results = self.review_collection.query(
            query_texts=[title],
            n_results=1,
            include=["documents", "metadatas", "distances"]
        )
        docs = results.get("documents", [])
        dists = results.get("distances", [])

        if docs and dists and dists[0] and dists[0][0] < (1 - 0.90):
            return docs[0], results["metadatas"][0]
        return None, None

    def store_review(self, title: str, summary: str, metadata: dict):
        self.review_collection.add(
            documents=[summary],
            ids=[title],
            metadatas=[metadata]
        )