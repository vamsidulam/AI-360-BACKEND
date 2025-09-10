# Backend Structure Overview

## 🏗️ Complete Project Structure

```
backend/
├── src/                          # Main source code
│   ├── __init__.py              # Main package initialization
│   ├── api/                     # API applications
│   │   ├── __init__.py         # API package initialization
│   │   ├── career_mentor/      # Career mentor API (profile extraction)
│   │   │   ├── __init__.py
│   │   │   └── main.py         # FastAPI app for profile extraction
│   │   └── job_profiles/       # Job profiles API (AI features)
│   │       ├── __init__.py
│   │       └── main.py         # FastAPI app for job profiles & AI
│   ├── core/                    # Core functionality
│   │   ├── __init__.py         # Core package initialization
│   │   ├── config/             # Configuration management
│   │   │   ├── __init__.py
│   │   │   └── settings.py     # Application settings
│   │   ├── database/           # Database operations
│   │   │   ├── __init__.py
│   │   │   ├── connection.py   # MongoDB connection
│   │   │   └── repositories.py # Database operations
│   │   ├── models/             # Data models and schemas
│   │   │   ├── __init__.py
│   │   │   └── schemas.py      # Pydantic models
│   │   └── utils/              # Utility functions
│   │       ├── __init__.py
│   │       └── validators.py   # URL validation utilities
│   ├── services/               # Business logic services
│   │   ├── __init__.py         # Services package initialization
│   │   ├── ai/                 # AI services
│   │   │   ├── __init__.py
│   │   │   └── gemini_service.py # Gemini AI integration
│   │   ├── extraction/         # Data extraction services
│   │   │   ├── __init__.py
│   │   │   ├── github.py       # GitHub data extraction
│   │   │   ├── linkedin.py     # LinkedIn profile scraping
│   │   │   └── codechef.py     # CodeChef stats extraction
│   │   └── processing/         # Data processing services
│   │       └── __init__.py
│   └── tests/                  # Test files
│       ├── test_chat.py        # AI chat endpoint tests
│       ├── test_roadmap.py     # Career roadmap tests
│       ├── test_fastapi.py     # Job profiles API tests
│       ├── test_gemini.py      # Gemini API tests
│       ├── test_recent_jobs.py # Recent jobs tests
│       └── test_chat_simple.py # Simple chat tests
├── docs/                       # Documentation
│   ├── README.md               # Main documentation
│   ├── README_FASTAPI.md      # FastAPI documentation
│   ├── README_SINGLE_ENDPOINT.md # Complete API guide
│   ├── README_CHAT_ENDPOINT.md # AI chat documentation
│   ├── README_ROADMAP_ENDPOINT.md # Career roadmap docs
│   ├── README_ROADMAP_IMAGE_ENDPOINT.md # Visual roadmap docs
│   └── RECENT_JOBS_ENDPOINT.md # Recent jobs documentation
├── scripts/                    # Utility scripts
│   ├── start.py               # Application startup script
│   └── run_tests.py           # Test runner script
├── requirements/               # Dependencies
│   ├── requirements.txt       # Complete requirements
│   └── requirements_fastapi.txt # FastAPI-specific requirements
├── main.py                    # Application entry point
├── README.md                  # Main project README
└── STRUCTURE.md               # This file
```

## 📦 Package Organization

### **API Package (`src/api/`)**
Contains the FastAPI applications:

#### **Career Mentor API (`src/api/career_mentor/`)**
- **Purpose**: Profile extraction from LinkedIn, GitHub, CodeChef
- **Main File**: `main.py` - FastAPI application with extraction endpoints
- **Endpoints**: `/extract`, `/extract-resume`, `/users/upsert`, `/health`

#### **Job Profiles API (`src/api/job_profiles/`)**
- **Purpose**: Job profiles, AI features, and career guidance
- **Main File**: `main.py` - FastAPI application with AI endpoints
- **Endpoints**: `/jobprofiles/*`, `/chat`, `/docs`

### **Core Package (`src/core/`)**
Contains core functionality and shared components:

#### **Configuration (`src/core/config/`)**
- **Purpose**: Application settings and environment management
- **Files**: `settings.py` - Settings dataclass and configuration functions

#### **Database (`src/core/database/`)**
- **Purpose**: Database connections and operations
- **Files**: 
  - `connection.py` - MongoDB connection management
  - `repositories.py` - Database CRUD operations

#### **Models (`src/core/models/`)**
- **Purpose**: Data models and schemas
- **Files**: `schemas.py` - Pydantic models for all data structures

#### **Utils (`src/core/utils/`)**
- **Purpose**: Utility functions and helpers
- **Files**: `validators.py` - URL validation and parsing functions

### **Services Package (`src/services/`)**
Contains business logic and external service integrations:

#### **AI Services (`src/services/ai/`)**
- **Purpose**: AI-powered features
- **Files**: `gemini_service.py` - Google Gemini AI integration

#### **Extraction Services (`src/services/extraction/`)**
- **Purpose**: Data extraction from external platforms
- **Files**:
  - `github.py` - GitHub repository data extraction
  - `linkedin.py` - LinkedIn profile scraping
  - `codechef.py` - CodeChef competitive programming stats

#### **Processing Services (`src/services/processing/`)**
- **Purpose**: Data processing and analysis
- **Files**: Ready for future processing services

## 🔄 Data Flow

### **Profile Extraction Flow**
1. **Request** → `src/api/career_mentor/main.py`
2. **Validation** → `src/core/models/schemas.py`
3. **Extraction** → `src/services/extraction/*.py`
4. **Storage** → `src/core/database/repositories.py`
5. **Response** → Structured data to client

### **AI Features Flow**
1. **Request** → `src/api/job_profiles/main.py`
2. **AI Processing** → `src/services/ai/gemini_service.py`
3. **Response** → AI-generated content to client

## 🧪 Testing Structure

### **Test Organization**
- **Location**: `src/tests/`
- **Naming**: `test_*.py` files
- **Coverage**: Each API and service has corresponding tests

### **Test Categories**
- **API Tests**: Endpoint functionality and responses
- **Service Tests**: Business logic and external integrations
- **Integration Tests**: End-to-end workflows

## 📚 Documentation Structure

### **Documentation Organization**
- **Location**: `docs/`
- **Purpose**: Comprehensive API and feature documentation

### **Documentation Files**
- **Main**: `README.md` - Project overview and setup
- **API**: `README_FASTAPI.md` - Job profiles API documentation
- **Features**: Individual feature documentation files
- **Structure**: `STRUCTURE.md` - This file

## 🚀 Deployment Structure

### **Entry Points**
- **Main**: `main.py` - Application entry point with CLI options
- **Scripts**: `scripts/start.py` - Development startup script

### **Configuration**
- **Environment**: `.env` file for environment variables
- **Dependencies**: `requirements/requirements.txt` for all dependencies

## 🔧 Development Workflow

### **Adding New Features**
1. **API Endpoint**: Add to appropriate API module in `src/api/`
2. **Business Logic**: Create service in `src/services/`
3. **Data Models**: Add to `src/core/models/`
4. **Configuration**: Update `src/core/config/`
5. **Tests**: Add corresponding tests in `src/tests/`

### **Code Organization Principles**
- **Separation of Concerns**: Each package has a specific responsibility
- **Dependency Injection**: Services are injected into API endpoints
- **Type Safety**: Full type hints throughout the codebase
- **Documentation**: Comprehensive docstrings and comments

## 📊 Benefits of This Structure

### **Maintainability**
- Clear separation of concerns
- Modular design for easy updates
- Consistent naming conventions

### **Scalability**
- Easy to add new APIs and services
- Pluggable architecture
- Clear dependency management

### **Testability**
- Isolated components for unit testing
- Clear interfaces between layers
- Comprehensive test coverage

### **Deployment**
- Multiple entry points for different use cases
- Environment-specific configuration
- Production-ready structure

This structure provides a clean, maintainable, and scalable foundation for the Career Mentor Backend application.
