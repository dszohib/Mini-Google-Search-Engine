import pandas as pd
import os

def generate_docs():
    os.makedirs("data", exist_ok=True)

    docs = [
        {"doc_id": 1, "title": "Python for Data Science", "content": "Python is widely used in data science, machine learning, and AI."},
        {"doc_id": 2, "title": "Machine Learning Basics", "content": "Machine learning models learn patterns from data using algorithms like regression and classification."},
        {"doc_id": 3, "title": "Deep Learning Overview", "content": "Deep learning uses neural networks to learn complex representations from large datasets."},
        {"doc_id": 4, "title": "SQL for Analytics", "content": "SQL is essential for data analysis and querying relational databases."},
        {"doc_id": 5, "title": "Natural Language Processing", "content": "NLP deals with text processing, sentiment analysis, and language modeling."},
        {"doc_id": 6, "title": "Data Visualization", "content": "Visualization tools like matplotlib and seaborn help explore trends and insights."},
        {"doc_id": 7, "title": "Big Data and Hadoop", "content": "Big data frameworks like Hadoop and Spark handle huge datasets efficiently."},
        {"doc_id": 8, "title": "Time Series Forecasting", "content": "Forecasting uses ARIMA, Prophet, and LSTM to predict future values from historical data."},
        {"doc_id": 9, "title": "Recommendation Systems", "content": "Recommendation engines suggest products or content using collaborative filtering."},
        {"doc_id": 10, "title": "Cloud Computing Basics", "content": "Cloud platforms like AWS, Azure, and GCP provide scalable infrastructure."}
    ]

    df = pd.DataFrame(docs)
    df.to_csv("data/documents.csv", index=False)

    print("✅ documents.csv generated inside data/")

if __name__ == "__main__":
    generate_docs()
