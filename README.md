# Flipkart Smart AI Search Retriever 🚀
#AI #RAG #BACKEND
Traditional e-commerce search engines operate like rigid dictionaries—if a user's query doesn't match the exact product catalog metadata spelling, the search fails. 

This repository contains a **production-ready Retrieval-Augmented Generation (RAG) search engine** modeled specifically for **Flipkart product data**. Instead of strict keyword matching, this system leverages dense vector embeddings to understand **human intent, semantic context, and synonyms**. It natively recognizes that phrases like *"budget phone"* and *"low cost"* share identical semantic meaning, returning hyper-relevant results based on intent rather than spelling.

---

## 🌟 Key Features

- **Semantic Intent Recognition:** Understands conceptual queries (e.g., *"long battery life"*, *"cheap gaming setup"*) instead of relying on exact keyword tags.
- **Production-Ready RAG Pipeline:** Combines efficient product data indexing with deep semantic retrieval for lightning-fast query processing.
- **Direct Link Input Handling:** Built to parse, ingest, and match user-supplied contextual links into the query loop efficiently.
- **Frictionless API Testing:** Simple URL-parameter query architecture makes integration effortless for external clients.

---

## 🕹️ Live Demo & API Testing

You can test the semantic capabilities of the live production API immediately by appending your query directly to the endpoint using the `?query=` parameter.

* **Base Testing Link:** [Test the Live API Endpoint](https://lnkd.in/gfzxfuia)
* **Example Query (Budget):** `https://lnkd.in/gfzxfuia?query=budget phone`
* **Example Query (Battery):** `https://lnkd.in/gfzxfuia?query=long battery`

---

## 🏗️ System Architecture

The pipeline uses a highly optimized architecture to ensure sub-second response times despite processing dense vector spaces:
+-------------------------------------------------------------+
|                     Flipkart Product Data                   |
|              (Catalog Items / Contextual Links)             |
+------------------------------+------------------------------+
|
Ingestion & Chunking
|
v
+-------------------------------------------------------------+
|                       Embedding Engine                      |
|            (Converts Text/Metadata into Vectors)            |
+------------------------------+------------------------------+
|
v
+-------------------------------------------------------------+
|                     Vector Database / Index                 |
|             (Stores High-Dimensional Product Embeddings)    |
+-------------------------------------------------------------+
^
|  Similarity Search
|  (Cosine / Dot Product)
+------------------------------+------------------------------+
|                     RAG Search Controller                   |
|        (Processes User Query -> Generates Dense Vector)     |
+------------------------------+------------------------------+
^
|
GET /?query=budget+phone (User Request)
|
+------------------------------+------------------------------+
|                        Client / Frontend                    |
|                (API Consumer / UI Presentation)             |
+-------------------------------------------------------------+


### Retrieval Workflow:
1. **Vectorization:** Product descriptions, specifications, and context from Flipkart data are embedded into high-dimensional vector spaces and indexed.
2. **Query Processing:** When a user hits the endpoint (e.g., `?query=low cost`), the system converts the unstructured string into a dense vector embedding in real time.
3. **Semantic Matching:** The engine performs a similarity search across the vector index to retrieve products that match the *intent* of the query, completely avoiding traditional keyword limitations.
4. **Response Delivery:** The structured, ranked product matches are served back to the user instantly.

---

## 🛠️ Tech Stack

- **Core Engine:** Python
- **Framework:** Flask / FastAPI (for handling high-throughput semantic queries)
- **Vector Storage:** Optimized Vector Indexing (e.g., FAISS / Chroma DB / Qdrant)
- **Embedding Generation:** Sentence-Transformers / OpenAI Embeddings
- **Data Source:** Flipkart Product Dataset Modeling

---

## ⚙️ Local Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/pranavkombra/Smart-Commerce-AI-Retriever.git](https://github.com/pranavkombra/Smart-Commerce-AI-Retriever.git)
cd Smart-Commerce-AI-Retriever
2. Set Up a Virtual Environment
Bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Run the Engine Locally
Bash
python app.py
The local server will start, allowing you to test queries at http://127.0.0.1:5000/?query=your_search_here.
