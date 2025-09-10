# Career Mentor Backend

A comprehensive, well-structured backend for AI-powered career guidance and profile analysis.

## 🏗️ Project Structure

```
backend/
├── src/                          # Main source code
│   ├── api/                     # API applications
│   │   ├── career_mentor/       # Career mentor API (profile extraction)
│   │   └── job_profiles/        # Job profiles API (AI features)
│   ├── core/                    # Core functionality
│   │   ├── config/             # Configuration management
│   │   ├── database/           # Database operations
│   │   ├── models/             # Data models and schemas
│   │   └── utils/              # Utility functions
│   ├── services/               # Business logic services
│   │   ├── ai/                 # AI services (Gemini integration)
│   │   ├── extraction/         # Data extraction services
│   │   └── processing/         # Data processing services
│   └── tests/                  # Test files
├── docs/                       # Documentation
├── scripts/                    # Utility scripts
├── requirements/               # Dependencies
└── main.py                    # Application entry point
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MongoDB (optional, for data persistence)

### Installation

1. **Clone and setup:**
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements/requirements.txt
```

2. **Configure environment variables:**
```bash
# Create .env file
cp .env.example .env

# Required for MongoDB
export MONGO_URL="mongodb+srv://username:password@cluster.mongodb.net/CareerMentor?retryWrites=true&w=majority"

# Optional: GitHub token for higher rate limits
export GITHUB_TOKEN="your_github_token"

# Optional: LinkedIn APIs (paid services)
export LEADMAGIC_API_KEY="your_leadmagic_api_key"
export PROXYCURL_API_KEY="your_proxycurl_api_key"
```

3. **Run the application:**
```bash
# Run both APIs (default)
python main.py

# Run specific API
python main.py --api career_mentor
python main.py --api job_profiles

# Run with auto-reload
python main.py --reload
```

## 📡 API Endpoints

### Career Mentor API (Profile Extraction)
- **POST** `/extract` - Extract profile data from LinkedIn, GitHub, CodeChef
- **POST** `/extract-resume` - Process resume files
- **POST** `/extract-resume-link` - Resume from Google Drive
- **POST** `/users/upsert` - User data management
- **GET** `/health` - Health check

### Job Profiles API (AI Features)
- **GET** `/jobprofiles/recent` - Get jobs posted in last 24 hours
- **GET** `/jobprofiles/roadmap` - Generate AI-powered career roadmap
- **GET** `/jobprofiles/roadmap/image` - Visual roadmap flowchart
- **POST** `/chat` - AI-powered chat assistance
- **GET** `/docs` - Interactive API documentation

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Run all tests
python -m pytest src/tests/

# Run specific test
python src/tests/test_chat.py
python src/tests/test_roadmap.py
python src/tests/test_fastapi.py
```

## 📚 Documentation

- **Main Documentation**: `docs/README.md`
- **API Documentation**: `docs/README_FASTAPI.md`
- **Chat Endpoint**: `docs/README_CHAT_ENDPOINT.md`
- **Roadmap Endpoint**: `docs/README_ROADMAP_ENDPOINT.md`
- **Visual Roadmaps**: `docs/README_ROADMAP_IMAGE_ENDPOINT.md`

## 🔧 Development

### Project Structure Details

#### **Core Package (`src/core/`)**
- **config/**: Application settings and configuration
- **database/**: MongoDB connections and operations
- **models/**: Pydantic data models and schemas
- **utils/**: Utility functions and validators

#### **Services Package (`src/services/`)**
- **ai/**: AI services (Gemini integration)
- **extraction/**: Data extraction from platforms
- **processing/**: Data processing and analysis

#### **API Package (`src/api/`)**
- **career_mentor/**: Profile extraction API
- **job_profiles/**: Job profiles and AI features API

### Adding New Features

1. **New API Endpoint**: Add to appropriate API module
2. **New Service**: Create in `src/services/`
3. **New Model**: Add to `src/core/models/`
4. **New Configuration**: Update `src/core/config/`

### Code Style

- Follow PEP 8 guidelines
- Use type hints
- Add docstrings to functions and classes
- Write tests for new features

## 🚀 Deployment

### Production Setup

1. **Environment Configuration:**
```bash
export MONGO_URL="your_production_mongo_url"
export GITHUB_TOKEN="your_github_token"
export GEMINI_API_KEY="your_gemini_api_key"
```

2. **Run with Gunicorn:**
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

3. **Docker Deployment:**
```bash
docker build -t career-mentor-backend .
docker run -p 8000:8000 career-mentor-backend
```

## 🔑 API Keys

The application uses several external APIs:

- **Gemini AI**: For career roadmaps and chat assistance
- **GitHub API**: For repository data extraction
- **LinkedIn**: For profile scraping (limited)
- **CodeChef**: For competitive programming stats
- **Kroki**: For flowchart image generation

## 📊 Features

### AI-Powered Career Guidance
- Personalized career roadmaps based on job requirements
- Interactive chat for career advice and job search help
- Visual flowchart generation for career paths
- Context-aware responses for different career topics

### Multi-Platform Data Extraction
- GitHub repository analysis
- LinkedIn profile scraping (limited)
- CodeChef competitive programming stats
- Resume processing with multiple methods

### Database Integration
- MongoDB for data persistence
- Async operations for performance
- Structured data storage and retrieval
- User data management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the documentation in `docs/`
- Review the test files for usage examples
- Open an issue on GitHub
