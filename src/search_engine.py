import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MiniSearchEngine:
    def __init__(self, data_path="data/documents.csv"):
        self.df = pd.read_csv(data_path)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.doc_vectors = self.vectorizer.fit_transform(self.df["content"])

    def search(self, query, top_k=5):
        query_vec = self.vectorizer.transform([query])
        similarity_scores = cosine_similarity(query_vec, self.doc_vectors).flatten()

        self.df["score"] = similarity_scores

        ranked = self.df.sort_values(by="score", ascending=False).head(top_k)

        return ranked[["doc_id", "title", "content", "score"]]
