# LangChain, LCEL & Generative AI - Master Technical Notes

---

## 1. Core LangChain Primitives

LangChain is a composable framework designed to build applications with Large Language Models (LLMs). It standardizes the interfaces between models, prompts, data ingestion, vector search, and execution chains.

### 1.1 Document Loaders
Document Loaders ingest raw data from heterogeneous sources (PDFs, Web pages, CSVs, JSON, Databases, Notion) and convert them into standardized `Document` objects:
```python
class Document:
    page_content: str
    metadata: dict  # Contains source, page_number, author, timestamp, etc.
```

- **PyPDFLoader / PDFPlumber**: Parses multi-page PDF documents and extracts raw text alongside page-level metadata.
- **WebBaseLoader**: Scrapes HTML pages using BeautifulSoup and strips styling tags.
- **DirectoryLoader**: Recursively scans filesystem directories for targeted file extensions.

---

### 1.2 Text Splitters (Data Chunking Strategies)
LLMs have finite context windows and semantic search performs best when chunks capture coherent, self-contained ideas:

1. **`RecursiveCharacterTextSplitter`** (Recommended):
   - Recursively splits by a list of delimiters: `["\n\n", "\n", " ", ""]`.
   - Preserves semantic paragraphs before falling back to line breaks or words.
   - Parameters: `chunk_size` (target character length) and `chunk_overlap` (sliding window buffer preventing severed sentences).

2. **`CharacterTextSplitter`**:
   - Splits on a single fixed delimiter (e.g., `"\n"`).

3. **`HTMLHeaderTextSplitter` & `MarkdownHeaderTextSplitter`**:
   - Splits structured documents based on headers (`#`, `##`, `<h3>`) and attaches the header hierarchy to chunk metadata.

4. **`RecursiveJsonSplitter`**:
   - Splits nested JSON structures while maintaining schema integrity and key paths.

---

### 1.3 Embeddings Models
Embeddings transform textual strings into dense vectors in high-dimensional continuous vector spaces $\mathbb{R}^d$:

$$\vec{v} = \text{Embed}(T)$$

Where semantically similar texts yield high Cosine Similarity:

$$\text{Cosine Similarity}(\vec{u}, \vec{v}) = \frac{\vec{u} \cdot \vec{v}}{\|\vec{u}\|_2 \|\vec{v}\|_2}$$

- **OpenAI Embeddings (`text-embedding-3-small` / `large`)**: 1536 to 3072 dimensions, optimized for semantic retrieval and multilingual search.
- **Ollama Embeddings (`nomic-embed-text`, `all-minilm`)**: Fully local, open-source embeddings with zero cloud API costs.
- **HuggingFace Embeddings (`sentence-transformers/all-mpnet-base-v2`)**: Local PyTorch execution on GPU/CPU.

---

### 1.4 Vector Stores & Retrievers
Vector databases store vector embeddings alongside original document texts and perform Approximate Nearest Neighbor (ANN) search:

- **FAISS (Facebook AI Similarity Search)**: In-memory C++ library optimized for high-throughput similarity search on CPUs and GPUs.
- **ChromaDB**: Lightweight, embeddable vector database with SQLite metadata persistence and native collection management.

```python
# Standard Retriever Interface
retriever = vectorstore.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k": 4, "score_threshold": 0.75}
)
```

---

## 2. LangChain Expression Language (LCEL)

LCEL is a declarative, composable language for chaining LangChain components with built-in support for streaming, asynchronous execution, and parallelization.

### The Pipe (`|`) Operator
Every LCEL object implements the `Runnable` interface:
```python
chain = prompt | model | output_parser
```

### Core Runnable Methods:
- `.invoke(input)`: Executes the chain synchronously on a single input.
- `.ainvoke(input)`: Asynchronous execution for high-concurrency web servers.
- `.stream(input)`: Yields output chunks token-by-token.
- `.batch([inputs])`: Processes a list of inputs in parallel using thread pools.

---

## 3. LangServe: Deploying Chains as Production REST APIs

LangServe automatically converts any LCEL Runnable into a production-ready FastAPI application with Swagger documentation and streaming endpoints:

```python
from fastapi import FastAPI
from langserve import add_routes

app = FastAPI(title="GenAI Translation Service")
add_routes(app, chain, path="/translate")
```

Exposed Endpoints:
- `POST /translate/invoke`
- `POST /translate/batch`
- `POST /translate/stream`
- `GET  /translate/playground` (Interactive web UI for testing)
