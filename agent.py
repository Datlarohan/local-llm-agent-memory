import hashlib
from pathlib import Path

import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter

from llm import chat, embed, tokens


class Agent:
    def __init__(self, db_path=".chroma"):
        client = chromadb.PersistentClient(path=db_path)
        space = {"hnsw:space": "cosine"}
        self.docs = client.get_or_create_collection("knowledge", metadata=space)
        self.memory = client.get_or_create_collection("memory", metadata=space)

    @staticmethod
    def _add(collection, texts):
        if texts:  # content hash as id, so re-ingesting never duplicates
            unique = {hashlib.sha256(t.encode()).hexdigest(): t for t in texts}
            collection.upsert(ids=list(unique), documents=list(unique.values()),
                              embeddings=embed(list(unique.values())))

    def ingest(self, folder="knowledge"):
        splitter = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=0)
        for path in Path(folder).glob("*.md"):
            self._add(self.docs, splitter.split_text(path.read_text(encoding="utf-8")))

    def remember(self, fact):
        self._add(self.memory, [fact])

    def recall(self, question, k=3):
        q, found = set(tokens(question)), []
        vector = embed([question])
        for col in (self.memory, self.docs):
            if col.count():
                res = col.query(query_embeddings=vector, n_results=min(k, col.count()))
                found += zip(res["distances"][0], res["documents"][0])
        ranked = [text for _, text in sorted(found)[:k]]
        offline = sorted(ranked, key=lambda t: len(q & set(tokens(t))), reverse=True)
        return ranked, [t for t in offline if q & set(tokens(t))]

    def ask(self, question):
        context, matches = self.recall(question)
        reply = chat("Answer from the context only; say you don't know if it is missing.\n"
                     f"Context: {context}\nQuestion: {question}")
        return reply or (matches[0] if matches else "I don't know.")
