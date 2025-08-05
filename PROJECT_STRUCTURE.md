# Task Management RAG Assistant - Project Structure

## Overview

This document provides a detailed explanation of the project structure for the Task Management RAG Assistant, a comprehensive system that combines document processing, vector search, and AI-powered task management.

## Architecture Overview

The system is designed as a two-part architecture:

1. **Data Collector (Offline Pipeline)** - Processes documents and builds search indices
2. **RAG Search App (Online Experience)** - Provides real-time task management with AI assistance

## Directory Structure

### Root Level
```
task-management-rag/
├── README.md                    # Main project documentation
├── requirements.txt             # Python dependencies
├── env.example                  # Environment variables template
├── docker-compose.yml           # Multi-service Docker setup
├── PROJECT_STRUCTURE.md         # This file
└── .gitignore                   # Git ignore rules
```

### Data Storage (`data/`)
```
data/
├── raw/                         # Raw input documents (PDFs, DOCs, etc.)
├── processed/                   # Cleaned and processed text documents
├── embeddings/                  # Generated vector embeddings
├── index/                       # Search indices for fast retrieval
└── uploads/                     # User-uploaded files
```

### Source Code (`src/`)

#### Configuration (`src/config/`)
```
src/config/
├── __init__.py
├── settings.py                  # Main application settings
└── logging_config.py            # Logging configuration
```

**Purpose**: Centralized configuration management using Pydantic settings.

#### Data Collector (`src/data_collector/`)
```
src/data_collector/
├── __init__.py
├── document_processor.py        # Main document processing pipeline
├── text_extractor.py            # Text extraction from various formats
├── chunker.py                   # Text chunking strategies
└── data_validator.py            # Data validation utilities
```

**Purpose**: Handles the offline document processing pipeline.

**Key Components**:
- **Document Processor**: Orchestrates the entire document processing workflow
- **Text Extractor**: Extracts text from PDF, DOC, DOCX, TXT, and other formats
- **Chunker**: Splits documents into optimal chunks for embedding
- **Data Validator**: Ensures data quality and consistency

#### Embeddings (`src/embeddings/`)
```
src/embeddings/
├── __init__.py
├── embedding_generator.py       # Embedding generation logic
├── vector_store.py              # Vector database operations
└── similarity_search.py         # Similarity search algorithms
```

**Purpose**: Manages vector embeddings and similarity search operations.

**Key Components**:
- **Embedding Generator**: Creates embeddings using Sentence Transformers
- **Vector Store**: Abstracts vector database operations (ChromaDB/Pinecone)
- **Similarity Search**: Implements semantic search algorithms

#### RAG Application (`src/rag_app/`)

##### API Layer (`src/rag_app/api/`)
```
src/rag_app/api/
├── __init__.py
├── routes.py                    # API route definitions
├── middleware.py                # API middleware (auth, rate limiting)
└── main.py                      # FastAPI application entry point
```

**Purpose**: RESTful API endpoints for task management and RAG operations.

**Key Endpoints**:
- `/api/v1/tasks` - Task CRUD operations
- `/api/v1/search` - Semantic search
- `/api/v1/documents` - Document management
- `/api/v1/chat` - AI-powered task assistance

##### Core RAG Logic (`src/rag_app/core/`)
```
src/rag_app/core/
├── __init__.py
├── retriever.py                 # Document retrieval logic
├── generator.py                 # Response generation using LLMs
├── orchestrator.py              # RAG pipeline orchestration
└── celery_app.py                # Background task configuration
```

**Purpose**: Core RAG functionality and AI-powered task assistance.

**Key Components**:
- **Retriever**: Finds relevant documents based on user queries
- **Generator**: Generates contextual responses using OpenAI
- **Orchestrator**: Coordinates the entire RAG pipeline
- **Celery App**: Handles background tasks (document processing, etc.)

##### Data Models (`src/rag_app/models/`)
```
src/rag_app/models/
├── __init__.py
├── task.py                      # Task data model
├── document.py                  # Document data model
├── response.py                  # Response data model
└── user.py                      # User data model
```

**Purpose**: Pydantic models for data validation and serialization.

##### Utilities (`src/rag_app/utils/`)
```
src/rag_app/utils/
├── __init__.py
├── text_utils.py                # Text processing utilities
└── validation.py                # Input validation
```

**Purpose**: Shared utility functions for the RAG application.

#### Database (`src/database/`)
```
src/database/
├── __init__.py
├── models.py                    # SQLAlchemy database models
├── connection.py                # Database connection management
└── migrations/                  # Database migrations
```

**Purpose**: Database operations and schema management.

#### Shared Utilities (`src/utils/`)
```
src/utils/
├── __init__.py
├── file_utils.py                # File handling utilities
├── security.py                  # Security utilities
└── monitoring.py                # Monitoring and logging
```

**Purpose**: Shared utilities across the entire application.

### Testing (`tests/`)
```
tests/
├── __init__.py
├── unit/                        # Unit tests
│   ├── test_data_collector.py
│   ├── test_embeddings.py
│   └── test_rag_app.py
├── integration/                 # Integration tests
│   ├── test_api.py
│   └── test_pipeline.py
└── fixtures/                    # Test data
```

**Purpose**: Comprehensive test suite for all components.

### Scripts (`scripts/`)
```
scripts/
├── setup.py                     # Project setup script
├── data_ingestion.py            # Data ingestion pipeline
├── build_index.py               # Index building script
└── deploy.py                    # Deployment script
```

**Purpose**: Utility scripts for project management and deployment.

### Documentation (`docs/`)
```
docs/
├── api/                         # API documentation
├── architecture/                # Architecture diagrams
└── user_guide/                  # User guides
```

**Purpose**: Comprehensive documentation for developers and users.

### Docker Configuration (`docker/`)
```
docker/
├── Dockerfile                   # Main application Dockerfile
├── docker-compose.yml           # Multi-service setup
├── docker-compose.dev.yml       # Development setup
├── nginx/                       # Nginx configuration
├── prometheus/                  # Prometheus configuration
└── grafana/                     # Grafana configuration
```

**Purpose**: Containerization and infrastructure configuration.

### Frontend (Optional)
```
frontend/
├── public/
├── src/
├── package.json
└── README.md
```

**Purpose**: Web-based user interface for task management.

### Jupyter Notebooks (`notebooks/`)
```
notebooks/
├── data_exploration.ipynb       # Data exploration and analysis
├── embedding_analysis.ipynb     # Embedding quality analysis
└── rag_evaluation.ipynb         # RAG system evaluation
```

**Purpose**: Experimental and analysis notebooks.

## Key Design Principles

### 1. Separation of Concerns
- **Data Collector**: Handles offline document processing
- **RAG App**: Manages real-time user interactions
- **Shared Components**: Reusable utilities and configurations

### 2. Modularity
- Each component is self-contained with clear interfaces
- Easy to test, maintain, and extend
- Support for different vector databases (ChromaDB, Pinecone)

### 3. Scalability
- Microservices architecture with Docker
- Background task processing with Celery
- Horizontal scaling capabilities

### 4. Monitoring and Observability
- Comprehensive logging with structured logs
- Metrics collection with Prometheus
- Dashboard visualization with Grafana

### 5. Security
- Environment-based configuration
- Input validation and sanitization
- Rate limiting and authentication

## Technology Stack

### Backend
- **Python 3.9+**: Core programming language
- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Primary database
- **Redis**: Caching and session management

### AI/ML
- **OpenAI API**: Large language model for generation
- **Sentence Transformers**: Embedding generation
- **LangChain**: RAG framework
- **ChromaDB/Pinecone**: Vector databases

### Infrastructure
- **Docker**: Containerization
- **Docker Compose**: Multi-service orchestration
- **Nginx**: Reverse proxy
- **Prometheus/Grafana**: Monitoring

## Development Workflow

### 1. Local Development
```bash
# Clone and setup
git clone <repository>
cd task-management-rag
cp env.example .env
# Edit .env with your configuration

# Install dependencies
pip install -r requirements.txt

# Run development server
python -m uvicorn src.rag_app.api.main:app --reload
```

### 2. Docker Development
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f app
```

### 3. Testing
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/
```

### 4. Data Processing
```bash
# Process documents
python scripts/data_ingestion.py --input-dir data/raw

# Build search index
python scripts/build_index.py --data-dir data/processed
```

## Deployment Considerations

### Production Setup
1. **Environment Configuration**: Use production environment variables
2. **Database**: Set up PostgreSQL with proper backups
3. **Vector Database**: Choose between ChromaDB (self-hosted) or Pinecone (cloud)
4. **Monitoring**: Configure Prometheus and Grafana
5. **Security**: Implement proper authentication and authorization
6. **SSL/TLS**: Configure HTTPS with proper certificates

### Scaling
- **Horizontal Scaling**: Multiple application instances behind load balancer
- **Database Scaling**: Read replicas and connection pooling
- **Vector Database**: Use cloud solutions for large-scale deployments
- **Caching**: Redis cluster for high availability

## Future Enhancements

### Planned Features
1. **Multi-modal Support**: Image and video processing
2. **Advanced Analytics**: Task performance metrics and insights
3. **Integration APIs**: Slack, Teams, email integrations
4. **Mobile App**: Native mobile application
5. **Advanced Search**: Hybrid search (keyword + semantic)
6. **Custom Models**: Fine-tuned models for specific domains

### Performance Optimizations
1. **Embedding Caching**: Cache frequently used embeddings
2. **Query Optimization**: Optimize search queries and retrieval
3. **Response Streaming**: Stream responses for better UX
4. **Background Processing**: Async document processing
5. **CDN Integration**: Content delivery for static assets

This project structure provides a solid foundation for building a scalable, maintainable, and feature-rich Task Management RAG Assistant system. 