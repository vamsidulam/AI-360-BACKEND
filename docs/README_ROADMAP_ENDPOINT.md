# Career Roadmap Endpoint - Gemini AI Integration

A new endpoint that uses **Google Gemini AI** to generate personalized career roadmaps for job roles based on job details.

## 🎯 Roadmap Endpoint

**GET** `/jobprofiles/roadmap`

Generates a detailed career roadmap for any job role using AI-powered analysis of job requirements, skills, and descriptions.

## 📋 Parameters

- **job_title** (required): Job title to generate roadmap for
- **description** (optional): Job description
- **skills** (optional): Comma-separated list of skills
- **requirements** (optional): Comma-separated list of requirements

## 🔧 Usage Examples

### Get roadmap for a job title (auto-fills from mock data)
```bash
curl "http://localhost:8000/jobprofiles/roadmap?job_title=Software Engineer"
```

### Get roadmap with custom parameters
```bash
curl "http://localhost:8000/jobprofiles/roadmap?job_title=Frontend Developer&description=Create beautiful user interfaces&skills=React, JavaScript, CSS, HTML&requirements=3+ years experience, Strong CSS skills"
```

### Get roadmap for Data Scientist (uses mock data lookup)
```bash
curl "http://localhost:8000/jobprofiles/roadmap?job_title=Data Scientist"
```

## 📊 Response Format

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

## 🤖 AI-Generated Roadmap Structure

The Gemini AI generates comprehensive roadmaps with these sections:

1. **Foundation Skills (0-6 months)**
   - Basic programming concepts
   - Core technologies
   - Essential tools

2. **Core Competencies (6-12 months)**
   - Advanced programming skills
   - Framework proficiency
   - Development methodologies

3. **Advanced Skills (1-2 years)**
   - Specialized technologies
   - Architecture patterns
   - Cloud platforms

4. **Specialization Areas (2-3 years)**
   - Domain expertise
   - Industry focus
   - Advanced concepts

5. **Leadership & Growth (3+ years)**
   - Mentorship skills
   - Project leadership
   - Technical strategy

6. **Learning Resources**
   - Recommended courses
   - Books and certifications
   - Online platforms

7. **Practical Projects**
   - Beginner projects
   - Intermediate applications
   - Advanced systems

8. **Networking & Community**
   - Meetups and conferences
   - Online communities
   - Professional networking

## 🚀 Features

- **AI-Powered**: Uses Google Gemini 1.5 Flash model
- **Smart Data Lookup**: Automatically finds job details from mock data
- **Customizable**: Accept custom job descriptions and requirements
- **Comprehensive**: 8-section detailed roadmap
- **Practical**: Actionable steps and milestones
- **Time-based**: Structured timeline (0-6 months to 3+ years)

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
- **Max Tokens**: 2048
- **Timeout**: 30 seconds

## 🧪 Testing

Run the comprehensive test script:
```bash
python test_roadmap.py
```

This tests:
- ✅ Job title only (auto-lookup)
- ✅ Custom parameters
- ✅ Mock data integration
- ✅ Full job data usage
- ✅ Error handling

## 📈 Current Status

✅ **AI Integration**: Gemini API working perfectly  
✅ **Roadmap Generation**: Comprehensive 8-section roadmaps  
✅ **Smart Lookup**: Auto-fills job data from mock profiles  
✅ **Custom Parameters**: Accepts custom job details  
✅ **Error Handling**: Robust error management  
✅ **Testing**: Full test coverage  

## 🎯 Perfect for Career Development

This endpoint provides:
- **Personalized Roadmaps**: Based on specific job requirements
- **AI Intelligence**: Leverages Google's latest AI model
- **Structured Learning**: Clear milestones and timeframes
- **Practical Guidance**: Actionable steps and resources
- **Industry Relevance**: Up-to-date with current trends

## 📋 Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/jobprofiles/recent` | GET | Get jobs posted in last 24 hours |
| `/jobprofiles/roadmap` | GET | **Generate AI-powered career roadmap** |
| `/docs` | GET | Interactive API documentation |

## 🔑 API Keys Used

- **RapidAPI Key**: `457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5`
- **Gemini API Key**: `AIzaSyCnLH8EjsPZ-xpwq-7i8r8pviGxQqL8rYI`

## 🎉 Success!

The roadmap endpoint is now fully functional and generating detailed, AI-powered career roadmaps for any job role! 🚀
