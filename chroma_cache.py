import hashlib
import os
import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction



class Cache:

    def __init__(self):


        self.chroma_client = chromadb.PersistentClient(path="./semantic_cache")

        self.embedding_func = OpenAIEmbeddingFunction(api_key=os.getenv("OPENAI_API_KEY"))
        self.review_collection = self.chroma_client.get_or_create_collection(
            name="cache",
            embedding_function=self.embedding_func
        )


    def semantic_lookup(self, title: str):
        results = self.review_collection.query(
            query_texts=[title],
            n_results=1,
        )
        cache_results = results.get("metadatas", [])
        dists = results.get("distances", [])

        if cache_results and dists and dists[0] and dists[0][0] < (1 - 0.90):
            return cache_results[0]
        else:
            return None
    

    def store_review(self, title: str, summary: str, analysis: str):
        uid = str(hash(title))

        self.review_collection.add(
            documents=[title],
            metadatas=[{"summary": summary, "analysis": analysis}],
            ids=[uid]
        )