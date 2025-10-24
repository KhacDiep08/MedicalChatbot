from tqdm import tqdm

def compute_mrr(benchmark_data, search_func, top_k=5):
    
    reciprocal_ranks = []

    for item in tqdm(benchmark_data, desc="Evaluating MRR", unit="query"):
        query = item["question"]
        
    
        golden_parent_q = item["question"]

        try:
            ranked_results = search_func(query, top_k=top_k)

        except Exception as e:
            print(f"⚠️ Lỗi khi search với query: {query[:50]}... | {e}")
            continue

        rank_found = None
        
     
        for rank, item in enumerate(ranked_results):
            idx, score = item  
            
            retrieved_parent_q = data[idx]["parent_question"]
            
            if golden_parent_q.lower().strip() == retrieved_parent_q.lower().strip():
                rank_found = rank + 1 
                break 

        reciprocal_ranks.append(1 / rank_found if rank_found else 0)

    # Trung bình MRR
    mrr_score = sum(reciprocal_ranks) / len(reciprocal_ranks) if reciprocal_ranks else 0
    return mrr_score

