# Recent Jobs API - Quadruple Endpoints

A comprehensive FastAPI application that provides **four powerful endpoints** for job seekers:
1. **Recent Jobs** - Get jobs posted in the last 24 hours
2. **Career Roadmaps** - AI-powered career development guidance
3. **Career Roadmap Images** - Visual flowchart diagrams
4. **AI Chat Assistant** - Interactive career advice and support

## 🎯 Available Endpoints

### 1. Recent Jobs Endpoint
**GET** `/jobprofiles/recent`

Returns only job profiles that were posted in the last 24 hours.

### 2. Career Roadmap Endpoint  
**GET** `/jobprofiles/roadmap`

Generates personalized career roadmaps using **Google Gemini AI** based on job requirements, skills, and descriptions.

### 3. Career Roadmap Image Endpoint
**GET** `/jobprofiles/roadmap/image`

Generate a career roadmap using Gemini AI, convert it to Mermaid flowchart format, and create a visual image using Kroki API.

### 4. AI Chat Assistant Endpoint
**POST** `/chat`

Send a message and get an intelligent AI response. Perfect for career guidance, job search advice, and general questions.

## 📋 Parameters

### Recent Jobs Endpoint
- **limit** (optional): Number of results to return (1-50, default: 10)

### Roadmap Endpoint
- **job_title** (required): Job title to generate roadmap for
- **description** (optional): Job description
- **skills** (optional): Comma-separated list of skills
- **requirements** (optional): Comma-separated list of requirements

### Roadmap Image Endpoint
- **job_title** (required): Job title to generate roadmap for
- **description** (optional): Job description
- **skills** (optional): Comma-separated list of skills
- **requirements** (optional): Comma-separated list of requirements

### Chat Endpoint
- **message** (required): Your question or message
- **context** (optional): Context for the conversation (default: "job_search_career")

## 🔧 Usage Examples

### Get recent jobs (default limit: 10)
```bash
curl "http://localhost:8000/jobprofiles/recent"
```

### Get 5 most recent jobs
```bash
curl "http://localhost:8000/jobprofiles/recent?limit=5"
```

### Get career roadmap for Software Engineer
```bash
curl "http://localhost:8000/jobprofiles/roadmap?job_title=Software Engineer"
```

### Get roadmap with custom parameters
```bash
curl "http://localhost:8000/jobprofiles/roadmap?job_title=Frontend Developer&description=Create beautiful user interfaces&skills=React, JavaScript, CSS, HTML&requirements=3+ years experience, Strong CSS skills"
```

### Get roadmap flowchart image
```bash
curl "http://localhost:8000/jobprofiles/roadmap/image?job_title=Software Engineer"
```

### Get roadmap image with custom parameters
```bash
curl "http://localhost:8000/jobprofiles/roadmap/image?job_title=Data Scientist&description=Analyze data and build machine learning models&skills=Python, R, SQL, Machine Learning, Statistics&requirements=Master degree, 3+ years experience, Strong analytical skills"
```

### Send a chat message
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How can I improve my resume for a software engineering position?",
    "context": "job_search_career"
  }'
```

## 📊 Response Formats

### Recent Jobs Response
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
        "posted_date": "2025-08-23",
        "experience_level": "senior",
        "remote_friendly": true
      }
    ],
    "total": 4,
    "timeframe": "last_24_hours",
    "current_time": "2025-08-23T03:39:57.086191",
    "twenty_four_hours_ago": "2025-08-22T03:39:57.086191"
  },
  "message": "Found 4 jobs posted in the last 24 hours",
  "source": "mock",
  "timestamp": "2025-08-23T03:39:57.086191"
}
```

### Roadmap Response
```json
{
  "success": true,
  "data": {
    "job_title": "Senior Software Engineer",
    "roadmap": "## Career Roadmap: Senior Software Engineer\n\nThis roadmap outlines a path to becoming a Senior Software Engineer...",
    "generated_at": "2025-08-23T04:08:39.155658",
    "ai_model": "Gemini Pro",
    "input_data": {
      "description": "We are looking for a Senior Software Engineer...",
      "skills": "Python, JavaScript, React, AWS, Docker, Kubernetes",
      "requirements": "5+ years of software development experience, Strong knowledge of Python..."
    }
  },
  "message": "Career roadmap generated successfully for Senior Software Engineer",
  "source": "gemini_ai",
  "timestamp": "2025-08-23T04:08:39.155658"
}
```

### Roadmap Image Response
```json
{
  "success": true,
  "data": {
    "job_title": "Software Engineer",
    "roadmap_text": "## Career Roadmap: Software Engineer\n\nThis roadmap outlines a path to becoming a Software Engineer...",
    "mermaid_code": "graph TD\n    A[Start: Software Engineer Career Path] --> B[Foundation Skills<br/>0-6 months]\n    ...",
    "flowchart_image_url": "https://kroki.io/mermaid/svg/eJyFks2OmzAURvd9iiuNppuCGsgwk0bVSOEnBKmqoqE7NA...",
    "generated_at": "2025-08-23T04:55:43.357179",
    "ai_model": "Gemini Pro",
    "image_service": "Kroki API",
    "input_data": {
      "description": "We are looking for a Software Engineer...",
      "skills": "Python, JavaScript, React, AWS, Docker, Kubernetes",
      "requirements": "5+ years of software development experience..."
    }
  },
  "message": "Career roadmap flowchart image generated successfully for Software Engineer",
  "source": "gemini_ai_kroki",
  "timestamp": "2025-08-23T04:55:43.357179"
}
```

### Chat Response
```json
{
  "success": true,
  "data": {
    "user_message": "What are the best programming languages to learn in 2025?",
    "ai_response": "The best programming languages for 2025 will depend on your career goals...",
    "context": "job_search_career",
    "generated_at": "2025-08-23T04:22:09.955597",
    "ai_model": "Gemini Pro"
  },
  "message": "AI response generated successfully",
  "source": "gemini_ai",
  "timestamp": "2025-08-23T04:22:09.955597"
}
```

## 🤖 AI-Generated Roadmap Structure

The Gemini AI generates comprehensive roadmaps with these sections:

1. **Foundation Skills (0-6 months)** - Basic programming concepts
2. **Core Competencies (6-12 months)** - Advanced programming skills  
3. **Advanced Skills (1-2 years)** - Specialized technologies
4. **Specialization Areas (2-3 years)** - Domain expertise
5. **Leadership & Growth (3+ years)** - Mentorship and leadership
6. **Learning Resources** - Courses, books, certifications
7. **Practical Projects** - Beginner to advanced projects
8. **Networking & Community** - Professional networking

## 🎨 Roadmap Image Features

### Visual Flowchart Structure
- **Main Career Path**: 6-phase progression from foundation to leadership
- **Supporting Elements**: Learning resources, projects, and networking
- **Color-Coded Nodes**: Different colors for different node types
- **Professional Styling**: Clean, modern visual design

### Image Generation Process
1. **AI Roadmap Generation**: Gemini AI creates detailed career roadmap
2. **Mermaid Conversion**: Text roadmap converted to Mermaid flowchart syntax
3. **Kroki Integration**: High-quality SVG images generated via Kroki API
4. **Direct URL Access**: Images accessible via direct URLs

## 💬 AI Chat Assistant Capabilities

### Career & Job Search Topics
- **Resume Writing**: Tips for creating compelling resumes
- **Interview Preparation**: Common questions and best practices
- **Career Development**: Skill development and career progression
- **Salary Negotiation**: Strategies for negotiating job offers
- **Professional Networking**: Building industry connections
- **Industry Insights**: Current trends and market information
- **Skill Development**: Learning paths and recommendations
- **Job Search Strategies**: Effective job hunting techniques

### General Assistance
- **Programming Questions**: Language recommendations and tutorials
- **Technology Trends**: Latest developments in tech
- **Learning Resources**: Courses, books, and platforms
- **General Knowledge**: Any topic you want to discuss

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

## 🧪 Testing

### Test recent jobs endpoint:
```bash
python test_recent_jobs.py
```

### Test roadmap endpoint:
```bash
python test_roadmap.py
```

### Test roadmap image endpoint:
```bash
python test_roadmap_image.py
```

### Test chat endpoint:
```bash
python test_chat.py
```

### Test simple chat:
```bash
python test_chat_simple.py
```

## 📚 API Documentation

- **Interactive docs**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔑 Configuration

The API keys and configuration are set in `fastapi_app.py`:

```python
RAPIDAPI_KEY = '457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5'
GEMINI_API_KEY = 'AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM'
PORT = int(os.environ.get('PORT', 8000))
```

## 🚀 Features

### Recent Jobs Endpoint
- **24-hour filtering**: Only returns jobs posted in last 24 hours
- **Configurable limit**: Control result count (1-50)
- **Real-time calculation**: Uses current server time
- **Mock data**: 8 realistic job profiles for testing

### Roadmap Endpoint
- **AI-Powered**: Uses Google Gemini 1.5 Flash model
- **Smart Data Lookup**: Automatically finds job details from mock data
- **Customizable**: Accept custom job descriptions and requirements
- **Comprehensive**: 8-section detailed roadmap
- **Practical**: Actionable steps and milestones

### Roadmap Image Endpoint
- **AI-Powered**: Uses Google Gemini 1.5 Flash model for roadmap generation
- **Visual Flowcharts**: Converts text roadmaps to Mermaid diagrams
- **Professional Images**: Generates high-quality SVG images via Kroki API
- **Smart Data Lookup**: Auto-fills job details from mock data
- **Customizable**: Accepts custom job descriptions and requirements
- **Structured Layout**: Clear visual hierarchy and flow
- **Color-Coded**: Different colors for different node types

### Chat Endpoint
- **AI-Powered**: Uses Google Gemini 1.5 Flash model
- **Context-Aware**: Different responses based on context
- **Career-Focused**: Specialized in job search and career advice
- **Real-time**: Instant responses to your questions
- **Comprehensive**: Handles various topics and questions
- **User-Friendly**: Simple JSON request/response format

## 📈 Current Status

✅ **Recent Jobs**: Returns 4 jobs posted today  
✅ **Roadmap Generation**: AI-powered career guidance  
✅ **Roadmap Images**: Visual flowchart diagrams via Kroki API  
✅ **Chat Assistant**: Intelligent, context-aware responses  
✅ **AI Integration**: Gemini API working perfectly  
✅ **Kroki Integration**: Image generation working perfectly  
✅ **Smart Lookup**: Auto-fills job data from mock profiles  
✅ **Custom Parameters**: Accepts custom job details  
✅ **Error Handling**: Robust error management  
✅ **Testing**: Full test coverage for all endpoints  

## 🎯 Perfect for Job Seekers

This API provides everything a job seeker needs:
- **Recent Opportunities**: Latest job postings (24 hours)
- **Career Guidance**: AI-powered roadmap generation
- **Visual Roadmaps**: Professional flowchart diagrams
- **Instant Support**: AI chat assistant for immediate help
- **Personalized Learning**: Based on specific job requirements
- **Practical Steps**: Actionable career development advice
- **Industry Relevance**: Up-to-date with current trends

## 📋 Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/jobprofiles/recent` | GET | **Get jobs posted in last 24 hours** |
| `/jobprofiles/roadmap` | GET | **Generate AI-powered career roadmap** |
| `/jobprofiles/roadmap/image` | GET | **Generate career roadmap flowchart image** |
| `/chat` | POST | **AI-powered chat assistant** |
| `/docs` | GET | Interactive API documentation |

## 💬 Example Chat Conversations

### Resume Help
**User**: "How can I improve my resume for a software engineering position?"
**AI**: "To improve your software engineering resume: 1. Quantify achievements... 2. Tailor it to each job... 3. Include relevant skills..."

### Interview Preparation
**User**: "What are the most common interview questions for a data scientist role?"
**AI**: "Common data scientist interview questions fall into these categories: Technical Skills, Coding challenges, Statistical concepts..."

### Career Development
**User**: "How can I transition from a junior developer to a senior developer?"
**AI**: "Transitioning from Junior to Senior Developer requires: 1. Skill Development... 2. Leadership experience... 3. Mentoring others..."

## 🎉 Success!

All four endpoints are now fully functional:
- **Recent Jobs**: Get the latest opportunities
- **Career Roadmaps**: Get AI-powered career guidance
- **Career Roadmap Images**: Get visual flowchart diagrams
- **AI Chat Assistant**: Get instant career advice and support

Perfect for job seekers looking for comprehensive career support! 🚀
