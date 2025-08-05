# Task Management RAG Assistant

A Retrieval-Augmented Generation (RAG) system for intelligent task management and assistance.

## Project Overview

This project implements a two-part system:
1. **Data Collector (Offline Pipeline)** - Processes and indexes task-related documents
2. **RAG Search App (Online Experience)** - Provides intelligent task management assistance

## Project Structure

```
task-management-rag/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment variables template
├── .gitignore                          # Git ignore rules
│
├── data/                               # Data storage
│   ├── raw/                           # Raw input documents
│   ├── processed/                     # Processed documents
│   ├── embeddings/                    # Vector embeddings
│   └── index/                         # Search indices
│
├── src/                               # Source code
│   ├── __init__.py
│   ├── config/                        # Configuration management
│   │   ├── __init__.py
│   │   ├── settings.py               # Application settings
│   │   └── logging_config.py         # Logging configuration
│   │
│   ├── data_collector/               # Part 1: Data Collector
│   │   ├── __init__.py
│   │   ├── document_processor.py     # Document processing logic
│   │   ├── text_extractor.py         # Text extraction from various formats
│   │   ├── chunker.py                # Text chunking strategies
│   │   └── data_validator.py         # Data validation utilities
│   │
│   ├── embeddings/                   # Embedding generation
│   │   ├── __init__.py
│   │   ├── embedding_generator.py    # Embedding generation logic
│   │   ├── vector_store.py           # Vector database operations
│   │   └── similarity_search.py      # Similarity search algorithms
│   │
│   ├── rag_app/                      # Part 2: RAG Search App
│   │   ├── __init__.py
│   │   ├── api/                      # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── routes.py             # API route definitions
│   │   │   └── middleware.py         # API middleware
│   │   ├── core/                     # Core RAG logic
│   │   │   ├── __init__.py
│   │   │   ├── retriever.py          # Document retrieval logic
│   │   │   ├── generator.py          # Response generation
│   │   │   └── orchestrator.py       # RAG pipeline orchestration
│   │   ├── models/                   # Data models
│   │   │   ├── __init__.py
│   │   │   ├── task.py               # Task data model
│   │   │   ├── document.py           # Document data model
│   │   │   └── response.py           # Response data model
│   │   └── utils/                    # Utility functions
│   │       ├── __init__.py
│   │       ├── text_utils.py         # Text processing utilities
│   │       └── validation.py         # Input validation
│   │
│   ├── database/                     # Database operations
│   │   ├── __init__.py
│   │   ├── models.py                 # Database models
│   │   ├── connection.py             # Database connection management
│   │   └── migrations/               # Database migrations
│   │
│   └── utils/                        # Shared utilities
│       ├── __init__.py
│       ├── file_utils.py             # File handling utilities
│       ├── security.py               # Security utilities
│       └── monitoring.py             # Monitoring and logging
│
├── tests/                            # Test suite
│   ├── __init__.py
│   ├── unit/                         # Unit tests
│   │   ├── test_data_collector.py
│   │   ├── test_embeddings.py
│   │   └── test_rag_app.py
│   ├── integration/                  # Integration tests
│   │   ├── test_api.py
│   │   └── test_pipeline.py
│   └── fixtures/                     # Test data
│
├── scripts/                          # Utility scripts
│   ├── setup.py                      # Project setup script
│   ├── data_ingestion.py             # Data ingestion pipeline
│   ├── build_index.py                # Index building script
│   └── deploy.py                     # Deployment script
│
├── docs/                             # Documentation
│   ├── api/                          # API documentation
│   ├── architecture/                 # Architecture diagrams
│   └── user_guide/                   # User guides
│
├── docker/                           # Docker configuration
│   ├── Dockerfile                    # Main application Dockerfile
│   ├── docker-compose.yml            # Multi-service setup
│   └── docker-compose.dev.yml        # Development setup
│
├── frontend/                         # Frontend application (optional)
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── README.md
│
└── notebooks/                        # Jupyter notebooks for experimentation
    ├── data_exploration.ipynb
    ├── embedding_analysis.ipynb
    └── rag_evaluation.ipynb
```

## Key Components

### 1. Data Collector (Offline Pipeline)
- **Document Processing**: Handles various document formats (PDF, DOC, TXT, etc.)
- **Text Extraction**: Extracts and cleans text content
- **Chunking**: Splits documents into manageable chunks for embedding
- **Embedding Generation**: Creates vector embeddings for semantic search
- **Index Building**: Builds search indices for efficient retrieval

### 2. RAG Search App (Online Experience)
- **API Layer**: RESTful API for task management operations
- **Retrieval Engine**: Finds relevant documents based on user queries
- **Generation Engine**: Generates contextual responses using LLMs
- **Task Management**: Core task CRUD operations
- **User Interface**: Web-based interface for task management

## Technology Stack

### Backend
- **Python 3.9+**: Core programming language
- **FastAPI**: Web framework for API development
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Primary database
- **Redis**: Caching and session management
- **ChromaDB/Pinecone**: Vector database for embeddings

### AI/ML
- **OpenAI API**: LLM for response generation
- **Sentence Transformers**: Embedding generation
- **LangChain**: RAG framework
- **Pydantic**: Data validation

### Infrastructure
- **Docker**: Containerization
- **Docker Compose**: Multi-service orchestration
- **Nginx**: Reverse proxy
- **Prometheus/Grafana**: Monitoring

## Getting Started

### Prerequisites
- Python 3.9+
- Docker and Docker Compose
- PostgreSQL
- Redis

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task-management-rag
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up database**
   ```bash
   python scripts/setup.py
   ```

5. **Run the application**
   ```bash
   # Development
   python -m uvicorn src.rag_app.api.main:app --reload
   
   # Production
   docker-compose up -d
   ```

## Usage

### Data Ingestion
```bash
python scripts/data_ingestion.py --input-dir data/raw --output-dir data/processed
```

### Building Search Index
```bash
python scripts/build_index.py --data-dir data/processed --index-dir data/index
```

### API Usage
```bash
# Search for tasks
curl -X POST "http://localhost:8000/api/v1/search" \
     -H "Content-Type: application/json" \
     -d '{"query": "Find tasks related to project planning"}'

# Create a new task
curl -X POST "http://localhost:8000/api/v1/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "New Task", "description": "Task description"}'
```

## Development

### Running Tests
```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/

# All tests with coverage
pytest --cov=src tests/
```

### Code Quality
```bash
# Linting
flake8 src/
black src/
isort src/

# Type checking
mypy src/
```

## Deployment

### Docker Deployment
```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f
```

### Production Considerations
- Use environment-specific configurations
- Implement proper logging and monitoring
- Set up CI/CD pipelines
- Configure backup strategies
- Implement security best practices

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

[Add your license information here]

## Support

For support and questions, please open an issue in the repository. 