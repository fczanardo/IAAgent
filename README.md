# Document Assistant – RAG with LangChain + ChromaDB

An intelligent document question-answering system powered by Retrieval-Augmented Generation (RAG). This project demonstrates practical implementation of modern AI techniques using **free and local embeddings** with **Groq's fast LLM API**.

## About

Document Assistant enables semantic search and question-answering over PDF documents using:
- **RAG (Retrieval-Augmented Generation)**: Combines vector search with LLM generation
- **Local Embeddings**: HuggingFace embeddings running locally (no API costs)
- **Groq API**: Ultra-fast LLM inference with Llama 3.1
- **Chunking**: Intelligent document segmentation with overlap
- **Vector Database**: ChromaDB for efficient similarity search
- **LangChain LCEL**: Modern expression language patterns for composable chains

## Why This Project?

Traditional keyword search fails to understand semantic meaning. This project solves that by:
- Converting documents into semantic vectors using local models
- Enabling natural language queries
- Providing accurate, context-aware answers from your documents
- Using free local embeddings (no OpenAI costs)
- Leveraging Groq's fast and affordable API
- Demonstrating production-ready RAG patterns with LCEL

## Key Features

- 📄 **PDF document processing** with PyPDF
- 🧩 **Intelligent text chunking** (800 chars with 120 char overlap)
- 🎯 **Local semantic embeddings** using HuggingFace Sentence Transformers
- 🗄️ **Vector storage** with ChromaDB (persistent, local database)
- 🔍 **Similarity search** retrieves top 4 most relevant chunks
- 🤖 **Groq LLM integration** (Llama 3.1-8B-Instant model)
- ⚡ **LCEL chain** for composable and efficient pipeline
- 💬 **Interactive Q&A loop** in the terminal

For a complete feature list, see [FEATURES.md](FEATURES.md).

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- **Groq API Key** (free tier available at https://console.groq.com)

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root and add your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key at: https://console.groq.com

## Dependencies

This project uses the following libraries:

### Core LangChain Packages
- **langchain**: Framework for LLM applications
- **langchain-community**: Community integrations and loaders
- **langchain-core**: Core abstractions and interfaces
- **langchain-text-splitters**: Text chunking utilities
- **langchain-groq**: Groq API integration
- **langchain-huggingface**: HuggingFace embeddings integration

### Supporting Libraries
- **groq**: Groq API client
- **chromadb**: Vector database for embeddings
- **pypdf**: PDF processing library
- **python-dotenv**: Environment variable management
- **sentence-transformers**: Local embedding models (all-mpnet-base-v2)

## Project Structure

```
.
├── README.md              # This file
├── PROJECT_BRIEF.md       # Project purpose and vision
├── ARCHITECTURE.md        # Technical architecture details
├── FEATURES.md            # Complete feature list
├── requirements.txt       # Python dependencies
├── .env                   # API keys (not committed to git)
├── .venv/                 # Virtual environment (not committed)
├── rag.py                 # Main RAG implementation
├── testllm.py             # Simple LLM test script
└── data/
    └── document.pdf       # Your PDF documents (place here)
```

## Usage

### 1. Prepare Your Documents

Place your PDF files in the `data/` directory. The default script looks for `data/document.pdf`.

### 2. Run the RAG Assistant

```bash
python rag.py
```

### 3. Ask Questions

The assistant will prompt you to ask questions about your PDF:

```
📘 RAG Assistant with Groq ready!

Ask something about the PDF (or 'exit'): What is the main topic of this document?

🟦 Answer: [AI-generated answer based on your document]
```

Type `exit` or `quit` to end the session.

## How It Works

1. **Document Loading**: Loads PDF from `data/document.pdf`
2. **Text Chunking**: Splits document into 800-character chunks with 120-char overlap
3. **Embedding Generation**: Converts chunks to vectors using local HuggingFace model
4. **Vector Storage**: Stores embeddings in ChromaDB for fast retrieval
5. **Query Processing**: When you ask a question:
   - Converts your question to a vector
   - Searches for the 4 most similar chunks
   - Passes relevant context to Groq's LLM
   - Generates a contextual answer

## Testing the LLM

To test if your Groq API is working:

```bash
python testllm.py
```

## Performance

- **First run**: ~30-60 seconds (downloads embedding model)
- **Subsequent runs**: ~5-10 seconds (loads cached model)
- **Query response**: ~1-2 seconds per question
- **Cost**: Free local embeddings + Groq's generous free tier

## Documentation

- **[PROJECT_BRIEF.md](PROJECT_BRIEF.md)**: Understand the project's purpose, problem it solves, and target audience
- **[ARCHITECTURE.md](ARCHITECTURE.md)**: Deep dive into system architecture, components, and technical decisions
- **[FEATURES.md](FEATURES.md)**: Complete list of current and planned features

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Author

**Fabio Cesar Zanardo**  
Email: fczanardo@gmail.com

## License

This project is for educational and demonstration purposes.
