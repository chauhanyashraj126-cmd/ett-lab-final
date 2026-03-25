# AI DevOps Copilot - Incident Response Assistant

A full-stack RAG application that provides dynamic AI suggestions when a simulated PagerDuty/Opsgenie alert occurs, by searching through past incidents and Slack threads.

## Project Structure

- `/frontend` - Premium React dashboard built with Vite + simple CSS, connecting to the FastAPI backend.
- `/backend` - FastAPI server utilizing LangChain, ChromaDB, and local embeddings (SentenceTransformers) for entirely local RAG generation.

## How to Run

1. **Start the backend API:**
   ```bash
   cd backend
   source venv/bin/activate
   uvicorn main:app --reload  
   ```

2. **Start the frontend UI:**
   ```bash
   cd frontend
   npm run dev
   ```

*Note: On your first startup of the backend, the HuggingFace embeddings model will be downloaded locally. Since we use `all-MiniLM-L6-v2`, it might take a few moments.*

## GitHub Commit Instructions

As requested, here are the ordered commits to push this to GitHub:

```bash
git init
echo "venv/" >> .gitignore
echo "node_modules/" >> .gitignore
echo "data/chroma_db/" >> backend/.gitignore
git add .
git commit -m "feat: initial commit of AI Incident Response Assistant scaffolding"

# If you were to add real AWS/Pagerduty connectors:
# git commit -m "feat: added datadog and opsgenie python wrappers for incident ingestion"
```
