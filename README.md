# 🚀 Flipkart Smart AI Search Retriever

**Search by intent, not just keywords.** A Retrieval-Augmented Generation (RAG) search engine for Flipkart product data.

`#AI` `#RAG` `#Backend`

---

## 📑 Table of Contents

- [The Problem](#-the-problem)
- [Key Features](#-key-features)
- [Live Demo](#️-live-demo)
- [Architecture](#️-architecture)
- [How Retrieval Works](#-how-retrieval-works)
- [Tech Stack](#️-tech-stack)
- [Getting Started](#️-getting-started)

---

## 🎯 The Problem

Traditional e-commerce search works like a rigid dictionary: if a query doesn't match the spelling in the product catalog, the search fails.

This project uses **dense vector embeddings** to understand **intent, context, and synonyms**. For example, it recognizes that *"budget phone"* and *"low cost"* express a similar need, and ranks results by meaning.

| Keyword search | Semantic search (this project) |
|---|---|
| Matches exact words | Matches meaning |
| Misses synonyms | Understands synonyms |
| Depends on catalog tags | Handles natural phrases such as *"cheap gaming setup"* |

---

## 🌟 Key Features

| Feature | Description |
|---|---|
| 🧠 **Semantic intent recognition** | Understands conceptual queries such as *"long battery life"* without relying on exact keyword tags |
| ⚡ **RAG pipeline** | Combines product data indexing with semantic retrieval for fast query processing |
| 🔗 **Direct link input** | Parses, ingests, and matches user-supplied contextual links within the query flow |
| 🧪 **Simple API testing** | Send a query through a single URL parameter |

---

## 🕹️ Live Demo

Add your search to the endpoint using the `?query=` parameter.

**[▶ Try the Live API](https://lnkd.in/gfzxfuia)**

| Use case | Example request |
|---|---|
| Budget | [`?query=budget%20phone`](https://lnkd.in/gfzxfuia?query=budget%20phone) |
| Battery | [`?query=long%20battery`](https://lnkd.in/gfzxfuia?query=long%20battery) |

---

## 🏗️ Architecture

```mermaid
flowchart TD
    subgraph Indexing
        A[Flipkart product data<br/>Catalog items and contextual links] --> B[Ingestion and chunking]
        B --> C[Embedding engine<br/>Text and metadata to vectors]
        C --> D[(Vector database / index)]
    end

    subgraph Querying
        E[Client / Frontend] -->|GET /?query=budget+phone| F[RAG search controller<br/>Query to dense vector]
        F -->|Similarity search<br/>cosine / dot product| D
        D -->|Ranked matches| F
        F -->|Response| E
    end
```

---

## 🔍 How Retrieval Works

1. **Vectorization:** Product descriptions, specifications, and context are embedded as high-dimensional vectors and indexed.
2. **Query processing:** A request such as `?query=low%20cost` is converted into a vector in real time.
3. **Semantic matching:** A similarity search over the index finds products that match the intent of the query.
4. **Response delivery:** Ranked product matches are returned to the client.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python |
| API framework | Flask / FastAPI |
| Vector storage | FAISS / Chroma DB / Qdrant |
| Embeddings | Sentence-Transformers / OpenAI Embeddings |
| Data | Flipkart product dataset modeling |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/pranavkombra/Smart-Commerce-AI-Retriever.git
cd Smart-Commerce-AI-Retriever
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

### 5. Test a query

Open this in your browser:

```text
http://127.0.0.1:5000/?query=budget%20phone
```

Or use `curl`:

```bash
curl "http://127.0.0.1:5000/?query=long%20battery"
```

---

⭐ If you find this project useful, consider giving it a star.
