import chromadb
from app.utils.loader import load_faq_data

class ChromaService:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("clinic_faq")
        self._initialize_data()

    def _initialize_data(self):
        faq_data = load_faq_data()
        for i, item in enumerate(faq_data):
            self.collection.add(
                ids=[str(i)],
                documents=[item["answer"]],
                metadatas=[{"question": item["question"]}]
            )

    def get_relevant_context(self, user_query: str, n_results: int = 2):
        results = self.collection.query(
            query_texts=[user_query],
            n_results=n_results
        )
        return " ".join(results["documents"][0])
