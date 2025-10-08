from sklearn.metrics.pairwise import cosine_similarity
import pickle


with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("models/tfidf_matrix.pkl", "rb") as f:
    tfidf_matrix = pickle.load(f)

with open("models/df.pkl", "rb") as f:
    df = pickle.load(f)


def search_phone(query, top_n=3):
    """Search phones using TF-IDF similarity"""
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
    top_indices = similarities.argsort()[-top_n:][::-1]

    results = df.iloc[top_indices][[
        "Company Name", "Model Name", "RAM", "Processor",
        "Battery Capacity", "Screen Size", "price_inr",
        "amazon_search", "flipkart_search"
    ]]

    return results