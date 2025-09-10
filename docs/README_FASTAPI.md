# FastAPI Job Profiles API

A modern, high-performance FastAPI application for searching and retrieving job profiles using RapidAPI.

## 🚀 Features

- **FastAPI Framework**: Modern, fast web framework with automatic API documentation
- **RapidAPI Integration**: Uses your API key for real job data
- **Advanced Search**: Multiple filtering options with experience level and remote-friendly filters
- **Automatic Documentation**: Interactive API docs at `/docs` and `/redoc`
- **Type Safety**: Full type hints and Pydantic models
- **CORS Support**: Cross-origin requests enabled
- **Mock Data Fallback**: Works without RapidAPI subscription

## 📋 API Endpoints

### 1. Get Job Profiles
**GET** `/jobprofiles`

Get job profiles with optional filtering.

**Query Parameters:**
- `query` (optional): Search term for job title, company, or skills
- `location` (optional): Job location filter
- `limit` (optional): Number of results (1-50, default: 10)

**Example:**
```bash
GET http://localhost:8000/jobprofiles?query=developer&location=remote&limit=5
```

### 2. Advanced Search
**GET** `/jobprofiles/search`

Advanced search with multiple filters.

**Query Parameters:**
- `query` (optional): Search term for job title, company, or skills
- `location` (optional): Job location filter
- `experience_level` (optional): junior, mid-level, senior, lead, executive
- `remote_friendly` (optional): true/false
- `limit` (optional): Number of results (1-50, default: 10)

**Example:**
```bash
GET http://localhost:8000/jobprofiles/search?experience_level=senior&remote_friendly=true
```

### 3. Get Profile by ID
**GET** `/jobprofiles/{id}`

Get a specific job profile by its ID.

**Example:**
```bash
GET http://localhost:8000/jobprofiles/1
```

### 4. Health Check
**GET** `/health`

Check if the API is running properly.

**Example:**
```bash
GET http://localhost:8000/health
```

### 5. API Documentation
**GET** `/docs`

Interactive API documentation (Swagger UI).

**GET** `/redoc`

Alternative API documentation (ReDoc).

## 🛠️ Setup

1. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn requests python-dotenv
   ```

2. **Start the server:**
   ```bash
   python fastapi_app.py
   ```

3. **Server will start on:** `http://localhost:8000`

## 📊 Response Format

### Success Response
```json
{
  "success": true,
  "data": {
    "profiles": [
      {
        "id": 1,
        "title": "Senior Software Engineer",
        "company": "TechCorp Inc.",
        "location": "San Francisco, CA",
        "type": "Full-time",
        "salary": "$140,000 - $180,000",
        "description": "We are looking for a Senior Software Engineer...",
        "requirements": [
          "5+ years of software development experience",
          "Strong knowledge of Python, JavaScript, and React"
        ],
        "skills": ["Python", "JavaScript", "React", "AWS", "Docker"],
        "posted_date": "2024-01-15",
        "experience_level": "senior",
        "remote_friendly": true
      }
    ],
    "total": 1,
    "query": "developer",
    "location": "remote",
    "limit": 10
  },
  "message": "Job profiles retrieved successfully (mock data)",
  "source": "mock",
  "timestamp": "2024-01-15T10:30:00.000Z"
}
```

### Error Response
```json
{
  "detail": "Error message here"
}
```

## 🔧 Usage Examples

### Using cURL

1. **Get all job profiles:**
   ```bash
   curl "http://localhost:8000/jobprofiles"
   ```

2. **Search for developer profiles:**
   ```bash
   curl "http://localhost:8000/jobprofiles?query=developer&location=remote"
   ```

3. **Get specific profile:**
   ```bash
   curl "http://localhost:8000/jobprofiles/1"
   ```

4. **Advanced search:**
   ```bash
   curl "http://localhost:8000/jobprofiles/search?experience_level=senior&remote_friendly=true"
   ```

### Using Python/Requests

```python
import requests

# Get job profiles
response = requests.get('http://localhost:8000/jobprofiles?query=developer')
profiles = response.json()

# Get specific profile
response = requests.get('http://localhost:8000/jobprofiles/1')
profile = response.json()

# Advanced search
response = requests.get('http://localhost:8000/jobprofiles/search?experience_level=senior')
results = response.json()
```

### Using JavaScript/Fetch

```javascript
// Get job profiles
const getProfiles = async () => {
  const response = await fetch('http://localhost:8000/jobprofiles?query=developer');
  const data = await response.json();
  console.log(data);
};

// Get specific profile
const getProfile = async (id) => {
  const response = await fetch(`http://localhost:8000/jobprofiles/${id}`);
  const data = await response.json();
  console.log(data);
};
```

## 🧪 Testing

Run the test script to verify all endpoints:

```bash
python test_fastapi.py
```

## 📚 API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔑 Configuration

The API key and configuration are set in `fastapi_app.py`:

```python
RAPIDAPI_KEY = '457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5'
RAPIDAPI_HOST = 'job-search-api1.p.rapidapi.com'
PORT = int(os.environ.get('PORT', 8000))
```

## 📋 Job Profile Structure

Each job profile contains:

- **id**: Unique identifier
- **title**: Job title
- **company**: Company name
- **location**: Job location
- **type**: Employment type (Full-time, Part-time, etc.)
- **salary**: Salary range
- **description**: Job description
- **requirements**: List of job requirements
- **skills**: Required skills
- **posted_date**: When the job was posted
- **experience_level**: Senior, Mid-level, Junior, etc.
- **remote_friendly**: Whether the job supports remote work

## 🚀 Performance Features

- **Async/Await**: Non-blocking I/O operations
- **Type Validation**: Automatic request/response validation
- **OpenAPI**: Automatic API specification generation
- **High Performance**: Built on Starlette and Pydantic

## 🔧 Development

To run in development mode:
```bash
python fastapi_app.py
```

## 🚀 Production Deployment

For production deployment:

1. **Install gunicorn:**
   ```bash
   pip install gunicorn
   ```

2. **Run with uvicorn:**
   ```bash
   uvicorn fastapi_app:app --host 0.0.0.0 --port 8000
   ```

3. **Set environment variables:**
   ```bash
   export PORT=8000
   export RAPIDAPI_KEY=your-api-key-here
   ```

## 📊 Mock Data

The API includes 6 realistic job profiles for testing:

1. **Senior Software Engineer** - TechCorp Inc. (Remote-friendly)
2. **Frontend Developer** - StartupXYZ (Remote)
3. **Data Scientist** - AnalyticsPro (On-site)
4. **DevOps Engineer** - CloudTech Solutions (Remote-friendly)
5. **Product Manager** - InnovateTech (On-site)
6. **Junior Developer** - CodeAcademy (Remote)

## 🔍 Search Capabilities

- **Text Search**: Search by job title, company name, or skills
- **Location Filter**: Filter by job location
- **Experience Level**: Filter by junior, mid-level, senior, lead, executive
- **Remote Filter**: Filter for remote-friendly positions
- **Combined Filters**: Use multiple filters simultaneously

## 📈 Advantages over Flask

- **Better Performance**: Built on Starlette (ASGI)
- **Automatic Documentation**: OpenAPI/Swagger integration
- **Type Safety**: Full type hints and validation
- **Modern Async**: Native async/await support
- **Better Error Handling**: Automatic error responses
- **Validation**: Automatic request/response validation

## 📄 License

MIT License
