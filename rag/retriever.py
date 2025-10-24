import faiss
import numpy as np
from rank_bm25 import BM25Okapi



# BM25 search setup

def bm25_search(query, top_k=5):
    tokenized_query = word_tokenize(query.lower())
    scores = bm25.get_scores(tokenized_query)
    scores = np.array(scores, dtype=np.float32)
    min_s, max_s = scores.min(), scores.max()
    if max_s != min_s:  
        scores = (scores - min_s) / (max_s - min_s)
    else:
        scores = np.ones_like(scores)
    ranked_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
    top_scores = [scores[i] for i in ranked_indices]
    
    ranked_results = [
        (rank, idx, float(top_scores[rank]))
        for rank, idx in enumerate(ranked_indices)
    ]
    results = [
        {
            "score": float(scores[i]),
            "question": data[i]["parent_question"],
            "answer": data[i]["text"],
        }
        for i in ranked_indices
    ]
    #return results
    return ranked_results, top_scores


# FAISS search setup

index = faiss.IndexFlatIP(dimension)
index.add(embeddings.astype(np.float32))

def faiss_search(query, top_k=5):
    query_vec = model.encode([query], normalize_embeddings=True)
    scores, indices = index.search(query_vec.astype(np.float32), top_k)
    ranked_results = [
        (rank, int(idx), float(scores[0][rank]))
        for rank, idx in enumerate(indices[0])
    ]
    results = [
        {
            "score": float(scores[0][i]),
            "question": data[indices[0][i]]["parent_question"],
            "answer": data[indices[0][i]]["text"],
        }
        for i in range(len(indices[0]))
    ]
    #return results
    return ranked_results, [float(s) for s in scores[0]]


# Hybrid search setup

def hybrid_search_RRF(query, top_k=5, k=60, weight_bm25=0.4, weight_faiss=0.6):
    bm25_ranked, _ = bm25_search(query, top_k=top_k * 2)
    faiss_ranked, _ = faiss_search(query, top_k=top_k * 2)

    rrf_scores = {}

    for rank, idx, _ in bm25_ranked:
        rrf_scores[idx] = rrf_scores.get(idx, 0) + (1.0 / (k + rank + 1)) * weight_bm25

    for rank, idx, _ in faiss_ranked:
        rrf_scores[idx] = rrf_scores.get(idx, 0) + (1.0 / (k + rank + 1)) * weight_faiss

    sorted_rrf = sorted(rrf_scores.items(), key=lambda item: item[1], reverse=True)

    results_full = [
        {
            "score": float(score),
            "question": data[idx]["parent_question"],
            "answer": data[idx]["text"],
        }
        for idx, score in sorted_rrf[:top_k]
    ]
    results = [(idx, float(score)) for idx, score in sorted_rrf[:top_k]]
    #return results_full
    return results