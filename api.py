"""
InsightForge AI - Persistent Memory System
Uses ChromaDB for long-term project memory + RAG over past reports.
"""

import chromadb
from chromadb.utils import embedding_functions
import os
from datetime import datetime
import json
from typing import List, Dict, Optional

# Initialize ChromaDB (persistent on disk)
PERSIST_DIR = "./chroma_db"
os.makedirs(PERSIST_DIR, exist_ok=True)

client = chromadb.PersistentClient(path=PERSIST_DIR)

# Use default embedding function (or switch to OpenAI if needed)
embedding_fn = embedding_functions.DefaultEmbeddingFunction()

# Collection for user projects
collection = client.get_or_create_collection(
    name="insightforge_projects",
    embedding_function=embedding_fn,
    metadata={"hnsw:space": "cosine"}
)

def save_project(user_id: str, project: Dict):
    """Save a project with embeddings for semantic search."""
    doc_id = f"{user_id}_{project['id']}"
    
    # Create rich document for retrieval
    document = f"""Topic: {project['topic']}
Date: {project['date']}
Mode: {project.get('agent_mode', 'Multi-Agent')}
Report Summary: {project['report'][:2000]}
Quality: {project.get('quality', 0.9)}"""
    
    collection.add(
        documents=[document],
        metadatas=[{
            "user_id": user_id,
            "project_id": project['id'],
            "topic": project['topic'],
            "date": project['date'],
            "agent_mode": project.get('agent_mode', 'Multi-Agent')
        }],
        ids=[doc_id]
    )
    
    # Also save full project to JSON for easy loading
    user_dir = f"./user_data/{user_id}"
    os.makedirs(user_dir, exist_ok=True)
    with open(f"{user_dir}/projects.json", "a") as f:
        f.write(json.dumps(project) + "\n")

def get_user_projects(user_id: str, limit: int = 20) -> List[Dict]:
    """Retrieve all projects for a user."""
    user_dir = f"./user_data/{user_id}"
    projects = []
    if os.path.exists(f"{user_dir}/projects.json"):
        with open(f"{user_dir}/projects.json", "r") as f:
            for line in f:
                if line.strip():
                    projects.append(json.loads(line))
    return projects[-limit:][::-1]  # Most recent first

def semantic_search_projects(user_id: str, query: str, n_results: int = 5) -> List[Dict]:
    """Semantic search across user's past reports."""
    results = collection.query(
        query_texts=[query],
        n_results=n_results,
        where={"user_id": user_id}
    )
    
    projects = []
    if results['ids']:
        for i, doc_id in enumerate(results['ids'][0]):
            meta = results['metadatas'][0][i]
            projects.append({
                "id": meta['project_id'],
                "topic": meta['topic'],
                "date": meta['date'],
                "similarity": 1 - results['distances'][0][i] if results['distances'] else 0.95
            })
    return projects

def get_project_by_id(user_id: str, project_id: str) -> Optional[Dict]:
    """Load full project by ID."""
    user_dir = f"./user_data/{user_id}"
    if os.path.exists(f"{user_dir}/projects.json"):
        with open(f"{user_dir}/projects.json", "r") as f:
            for line in f:
                proj = json.loads(line)
                if proj['id'] == project_id:
                    return proj
    return None