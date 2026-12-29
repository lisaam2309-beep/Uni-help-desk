import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource
def load_resources():
    index = faiss.read_index(str(config.INDEX_PATH))
    with open(config.CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    model = SentenceTransformer(config.EMBED_MODEL)
    return index, chunks, model


def search(question):
    index, chunks, model = load_resources()
    q = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(q, config.TOP_K)
    return [
        {**chunks[i], "score": float(s)}
        for s, i in zip(scores[0], ids[0])
        if i != -1 and s >= config.MIN_SCORE
    ]
