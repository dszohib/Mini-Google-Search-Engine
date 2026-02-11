import os
import sys
import pandas as pd

# Add project root directory to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from search_engine import MiniSearchEngine


def run_search():
    os.makedirs("outputs", exist_ok=True)

    engine = MiniSearchEngine()

    query = input("🔍 Enter your search query: ")
    results = engine.search(query)

    results.to_csv("outputs/ranked_results.csv", index=False)

    print("\n✅ Search Results:")
    print(results)
    print("\n📌 Saved to outputs/ranked_results.csv")


if __name__ == "__main__":
    run_search()
