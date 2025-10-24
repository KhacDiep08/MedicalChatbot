from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
from tqdm import tqdm

# Embedding

corpus = [word_tokenize(doc.lower()) for doc in answers]
bm25 = BM25Okapi(corpus)

model = SentenceTransformer("BAAI/bge-base-en-v1.5")

embeddings = []
for ans in tqdm(answers, desc="Encoding answers"):
    emb = model.encode(ans, normalize_embeddings=True)
    embeddings.append(emb)
embeddings = np.array(embeddings)

dimension = embeddings.shape[1]

