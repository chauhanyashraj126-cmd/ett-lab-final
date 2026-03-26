import os
import json
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

class RagEngine:
    def __init__(self):
        self.persist_directory = "./data/chroma_db"
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vectorstore = None

    def load_or_create_index(self):
        # Check if index exists by checking if dir exists and isn't empty
        if os.path.exists(self.persist_directory) and len(os.listdir(self.persist_directory)) > 0:
            self.vectorstore = Chroma(persist_directory=self.persist_directory, embedding_function=self.embeddings)
        else:
            self.ingest_data()

    def ingest_data(self):
        print("Ingesting data into ChromaDB...")
        # Load mock data
        with open("./data/mock_incidents.json", "r") as f:
            incidents = json.load(f)
            
        with open("./data/mock_slack_threads.json", "r") as f:
            slack_threads = json.load(f)
            
        texts = []
        metadatas = []
        
        # Ingest incidents
        for inc in incidents:
            content = f"Incident: {inc['title']}\nDescription: {inc['description']}\nService: {inc['service']}"
            texts.append(content)
            metadatas.append({"type": "incident", "id": inc["id"], "status": inc["status"]})
            
        # Ingest slack threads
        for thread in slack_threads:
            messages = " ".join([m["content"] for m in thread["messages"]])
            content = f"Slack Discussion for {thread['incident_id']}: {messages}"
            texts.append(content)
            metadatas.append({"type": "slack_thread", "incident_id": thread["incident_id"]})
            
        self.vectorstore = Chroma.from_texts(
            texts=texts,
            metadatas=metadatas,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        print("Data ingested properly.")

    def analyze_alert(self, alert_text: str):
        if not self.vectorstore:
            self.load_or_create_index()
            
        # Retrieve similar docs using ChromaDB (RAG mechanism)
        docs = self.vectorstore.similarity_search(alert_text, k=3)
        
        # IMPORTANT: In a production set-up, we would take these `docs` and pass them alongside
        # `alert_text` into an LLM call (e.g. via OpenAI) to dynamically synthesize a response.
        # Below is a simulated LLM generation for out-of-the-box local demo purposes.
        
        relevant_incidents = [doc.metadata.get('id') for doc in docs if doc.metadata.get('type') == 'incident']
        
        if "Orders" in alert_text or "latency" in alert_text.lower():
            suggested_steps = [
                "Check Datadog for CPU spikes on the orders-db.",
                "Run `SELECT * FROM pg_stat_activity` to find long-running queries.",
                "Terminate runaway reporting queries using `pg_terminate_backend()`."
            ]
        elif "502" in alert_text or "gateway" in alert_text.lower():
            suggested_steps = [
                "Check Nginx proxy error logs for 'Too many open files'.",
                "Increase worker_connections in nginx.conf.",
                "Check host ulimit limits and consider scaling out."
            ]
        else:
             suggested_steps = [
                "Investigate the alert on your primary monitoring dashboard.",
                "Check recent deployments to the affected service.",
                "Page the service owner if metrics are dropping."
            ]

        return {
            "root_cause_analysis": "Based on retrieved context, the alert pattern strongly matches historical incidents involving resource exhaustion or misconfiguration.",
            "suggested_steps": suggested_steps,
            "similar_incidents": relevant_incidents,
            "raw_context": [{"content": d.page_content, "metadata": d.metadata} for d in docs]
        }
