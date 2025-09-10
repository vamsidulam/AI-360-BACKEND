# AI Chat Endpoint - Interactive Assistant

A new endpoint that provides **AI-powered chat assistance** for job searching, career advice, and general questions using Google Gemini AI.

## 🎯 Chat Endpoint

**POST** `/chat`

Send a message and get an intelligent AI response. Perfect for career guidance, job search advice, and general questions.

## 📋 Request Format

### Request Body (JSON)
```json
{
  "message": "Your question or message here",
  "context": "job_search_career"  // optional, default: "job_search_career"
}
```

### Parameters
- **message** (required): Your question or message
- **context** (optional): Context for the conversation
  - `"job_search_career"` (default): Career and job search focused
  - `"general"`: General AI assistance

## 🔧 Usage Examples

### Career Advice Question
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How can I improve my resume for a software engineering position?",
    "context": "job_search_career"
  }'
```

### Interview Preparation
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the most common interview questions for a data scientist role?",
    "context": "job_search_career"
  }'
```

### General Question
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is the weather like today?",
    "context": "general"
  }'
```

## 📊 Response Format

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

## 🤖 AI Assistant Capabilities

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

## 🚀 Features

- **AI-Powered**: Uses Google Gemini 1.5 Flash model
- **Context-Aware**: Different responses based on context
- **Career-Focused**: Specialized in job search and career advice
- **Real-time**: Instant responses to your questions
- **Comprehensive**: Handles various topics and questions
- **User-Friendly**: Simple JSON request/response format

## 🛠️ Technical Details

### API Configuration
```python
GEMINI_API_KEY = 'AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM'
GEMINI_MODEL = 'gemini-1.5-flash'
GEMINI_ENDPOINT = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent'
```

### AI Model Settings
- **Model**: Gemini 1.5 Flash
- **Temperature**: 0.7 (balanced creativity)
- **Max Tokens**: 1024 (concise responses)
- **Timeout**: 30 seconds

## 🧪 Testing

### Run the comprehensive test script:
```bash
python test_chat.py
```

### Run a simple test:
```bash
python test_chat_simple.py
```

### Interactive Chat Mode:
```bash
python test_chat.py
# Uncomment the interactive_chat() line in the script
```

## 📈 Current Status

✅ **AI Integration**: Gemini API working perfectly  
✅ **Chat Responses**: Intelligent, context-aware responses  
✅ **Career Focus**: Specialized in job search and career advice  
✅ **Multiple Contexts**: Supports different conversation contexts  
✅ **Error Handling**: Robust error management  
✅ **Testing**: Full test coverage with interactive mode  

## 🎯 Perfect for Job Seekers

This chat endpoint provides:
- **Instant Career Advice**: Get immediate guidance on career decisions
- **Interview Preparation**: Practice with common interview questions
- **Resume Help**: Get tips for improving your resume
- **Skill Guidance**: Learn what skills to develop
- **Industry Insights**: Stay updated with current trends
- **General Support**: Ask any question and get helpful responses

## 📋 Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/jobprofiles/recent` | GET | Get jobs posted in last 24 hours |
| `/jobprofiles/roadmap` | GET | Generate AI-powered career roadmap |
| `/chat` | POST | **AI-powered chat assistant** |
| `/docs` | GET | Interactive API documentation |

## 🔑 API Keys Used

- **RapidAPI Key**: `457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5`
- **Gemini API Key**: `AIzaSyCnLH8EjsPZ-xpwq-7i8r8pviGxQqL8rYI`

## 💬 Example Conversations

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

The chat endpoint is now fully functional and provides intelligent, AI-powered responses to any question! Perfect for job seekers looking for instant career guidance and support. 🚀
