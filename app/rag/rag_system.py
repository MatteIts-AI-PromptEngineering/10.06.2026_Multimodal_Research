import logging

from app.rag import embedder, retriever
from config import *


class RagSystem:
    def __init__(
            self,
            embedding_model,
            database_url,
            top_k
    ):
        print("-> Inizializzazione RagSystem")
        self.embedder  = embedder.Embedder(embedding_model, database_url)
        self.retriever = retriever.Retriever(embedding_model, top_k)
        print("RagSystem inizializzato")

        # TODO: dobbiamo centralizzare tutto in RagSystem cosi instanzieremo solo quello



