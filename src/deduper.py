from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def remove_duplicates(articles, threshold=0.8):
    texts = [a["summary"] for a in articles]
    tfidf = TfidfVectorizer().fit_transform(texts)
    sim_matrix = cosine_similarity(tfidf)
    to_remove = set()
    for i in range(len(sim_matrix)):
        for j in range(i+1, len(sim_matrix)):
            if sim_matrix[i][j] > threshold:
                to_remove.add(j)
    return [a for idx, a in enumerate(articles) if idx not in to_remove]
