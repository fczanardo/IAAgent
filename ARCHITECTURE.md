# Architecture Documentation

## System Overview

Document Assistant is built on a modular RAG (Retrieval-Augmented Generation) architecture that separates concerns into distinct processing stages.

## High-Level Architecture

```
PDF Document → Loader → Chunker → Embeddings → Vector DB → Retriever → LLM → Answer
                                                    ↓
                                                 Chroma
                                                    ↓
                                                 Agent Tools
```

## Core Components

### 1. Document Loader
- **Purpose**: Extract text content from PDF files
- **Technology**: PyPDF
- **Input**: PDF file path
- **Output**: Raw text content

### 2. Text Chunker
- **Purpose**: Split documents into semantically meaningful segments
- **Strategy**: Character-based splitting with overlap
- **Configuration**:
  - Chunk size: Optimized for embedding model context
  - Overlap: Ensures context continuity between chunks
- **Output**: List of text chunks with metadata

### 3. Embedding Generator
- **Purpose**: Convert text chunks into vector representations
- **Technology**: HuggingFace Sentence Transformers
- **Model**: all-mpnet-base-v2 (local, free)
- **Output**: Dense vectors capturing semantic meaning

### 4. Vector Database (ChromaDB)
- **Purpose**: Store and retrieve embeddings efficiently
- **Technology**: ChromaDB (persistent local storage)
- **Features**:
  - Similarity search
  - Metadata filtering
  - Persistent storage
- **Index Type**: HNSW (Hierarchical Navigable Small World)

### 5. Retriever
- **Purpose**: Find relevant document chunks for queries
- **Method**: Semantic similarity search
- **Configuration**:
  - Top-k results
  - Similarity threshold
  - Metadata filters (optional)

### 6. LLM Integration
- **Purpose**: Generate natural language answers
- **Technology**: LangChain + Groq API
- **Model**: Llama 3.1-8B-Instant
- **Framework**: LCEL (LangChain Expression Language)
- **Features**:
  - Context-aware responses
  - Source attribution
  - Fast inference (Groq)

### 7. Agent System
- **Purpose**: Intelligent tool selection and reasoning
- **Tools**:
  - Vector search tool
  - Document retrieval tool
- **Capabilities**:
  - Multi-step reasoning
  - Tool composition
  - Error handling
- **Status**: Planned feature

## Data Flow

### Indexing Pipeline
1. Load PDF document
2. Extract text content
3. Split into chunks with overlap
4. Generate embeddings for each chunk
5. Store embeddings + metadata in ChromaDB
6. Create index for fast retrieval

### Query Pipeline
1. Receive user question
2. Generate query embedding
3. Search vector database for similar chunks
4. Retrieve top-k relevant contexts
5. Construct prompt with context + question
6. Send to LLM
7. Return generated answer with sources

### Agent Pipeline
1. Receive user question
2. Agent analyzes question
3. Agent selects appropriate tool(s)
4. Execute tool(s) to gather information
5. Agent reasons about results
6. Generate final answer

## Technical Decisions

### Why ChromaDB?
- Lightweight and easy to deploy
- Supports persistent storage
- Excellent for development and small-scale production
- Python-native with simple API

### Why LangChain?
- Abstracts complex LLM operations
- Built-in RAG patterns
- Extensive tool ecosystem
- Active community and regular updates

### Why HuggingFace Embeddings?
- Free and runs locally
- High-quality semantic representations
- No API costs
- all-mpnet-base-v2 model is well-tested and reliable

### Why Groq?
- Ultra-fast inference (faster than OpenAI)
- Free tier with generous limits
- Compatible with LangChain
- Llama 3.1 models provide high quality
### Chunking Strategy
- Character-based splitting for simplicity
- Overlap ensures context isn't lost at boundaries
- Configurable for different document types

## Scalability Considerations

### Current Implementation
- Local ChromaDB instance
- Single-threaded processing
- Suitable for: Development, demos, small document sets

### Production Enhancements
- **Vector DB**: Migrate to Pinecone, Weaviate, or Qdrant for scale
- **Embedding**: Batch processing for large documents
- **Caching**: Add Redis for frequent queries
- **API**: Wrap in FastAPI for service deployment
- **Monitoring**: Add logging and metrics

## Security Considerations

- API keys stored in `.env` (not committed)
- Input validation for file uploads
- Rate limiting for API calls
- Access control for document collections

## Extension Points

1. **Multi-format support**: Add DOCX, TXT, HTML loaders
2. **Advanced chunking**: Semantic or structure-aware splitting
3. **Hybrid search**: Combine vector + keyword search
4. **Reranking**: Add cross-encoder for result refinement
5. **Multi-modal**: Support images and tables in PDFs
6. **Conversation memory**: Add chat history for context
7. **Custom tools**: Extend agent with domain-specific capabilities

## Dependencies

- **langchain**: Core framework for LLM applications
- **langchain-groq**: Groq API integration
- **langchain-huggingface**: HuggingFace embeddings integration
- **langchain-community**: Community tools and integrations
- **langchain-core**: Core abstractions
- **langchain-text-splitters**: Text chunking utilities
- **chromadb**: Vector database
- **pypdf**: PDF processing
- **python-dotenv**: Environment configuration
- **sentence-transformers**: Local embedding models
- **groq**: Groq API client

## File Structure

```
.
├── README.md              # Setup and usage
├── PROJECT_BRIEF.md       # Purpose and vision
├── ARCHITECTURE.md        # This file
├── FEATURES.md            # Feature list
├── requirements.txt       # Python dependencies
├── .env                   # API keys (gitignored)
├── .venv/                 # Virtual environment
├── rag.py                 # Main RAG implementation
├── testllm.py            # LLM test script
└── data/
    └── document.pdf       # Input PDF
```

## Performance Characteristics

- **Indexing**: ~1-2 seconds per page
- **Query**: < 1 second end-to-end
- **Memory**: ~100-500 MB for typical document set
- **Storage**: ~1-5 MB per document (depends on size)
