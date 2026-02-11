import streamlit as st
from src.search_engine import MiniSearchEngine
import os

st.set_page_config(page_title="Mini Google Search Engine", layout="wide")

st.title("🔍 Mini Google Search Engine (TF-IDF Ranking)")
st.write("A simple search engine that ranks documents using TF-IDF + Cosine Similarity.")

if not os.path.exists("data/documents.csv"):
    st.error("❌ Dataset not found. Run: python src/generate_documents.py")
    st.stop()

engine = MiniSearchEngine()

query = st.text_input("Enter your search query:")

top_k = st.slider("Number of results", 1, 10, 5)

if st.button("Search"):
    if query.strip() == "":
        st.warning("Please enter a search query.")
    else:
        results = engine.search(query, top_k=top_k)

        st.subheader("📌 Ranked Search Results")
        st.dataframe(results, use_container_width=True)

        for _, row in results.iterrows():
            st.markdown(f"### {row['title']}")
            st.write(row["content"])
            st.write(f"📌 Similarity Score: **{row['score']:.4f}**")
            st.write("---")
