# User Data Management System

This document describes the user data management system that stores extracted profile data, skills, projects, experience, and resume information in MongoDB and Pinecone.

## Features

### 🔐 Authentication
- **Email-based Authentication**: User identification through email headers
- **Token Verification**: Automatic verification of user tokens
- **User Profile Management**: Store and retrieve user profile information

### 📊 Data Storage
- **MongoDB**: Store structured user data in collections
- **Pinecone**: Store vector embeddings for similarity search
- **Data Organization**: Separate collections for different data types

### 🎯 Data Types Stored

#### User Profile
- User ID (from email)
- Email address
- Username
- First and last name
- Creation and update timestamps

#### Skills Data
- List of user skills
- Top programming languages
- Skill proficiency levels
- Data sources (resume, GitHub, LinkedIn, CodeChef)

#### Projects Data
- GitHub repositories
- Total repository count
- Total stars and forks
- Project descriptions and links

#### Experience Data
- Work experience from resume
- LinkedIn experience
- Total years of experience
- Current position and company

#### CodeChef Profile
- Handle and rating
- Stars and rankings
- Problems solved count
- Certificates earned

#### Resume Data
- Complete resume extraction
- Skills, experience, education
- Projects and achievements
- Languages and certifications

## API Endpoints

### Authentication Required Endpoints

All user data endpoints require a valid user email in the X-User-Email header:
```
X-User-Email: user@example.com
```

### Profile Management

#### `POST /user/extract-and-store`
Extract profile data and store it for the authenticated user.

**Request Body:**
```json
{
  "linkedin_url": "https://linkedin.com/in/username",
  "github_url": "https://github.com/username",
  "codechef_url": "https://codechef.com/users/username"
}
```

#### `POST /user/store-resume`
Store resume data for the authenticated user.

**Request Body:**
```json
{
  "resume_file": "base64_encoded_file_content",
  "file_type": "pdf",
  "candidate_name": "John Doe",
  "email": "john@example.com"
}
```

### Data Retrieval

#### `GET /user/profile`
Get complete user profile data summary.

#### `GET /user/skills`
Get user skills summary.

#### `GET /user/projects`
Get user projects summary.

#### `GET /user/codechef`
Get user CodeChef profile summary.

#### `GET /user/resume`
Get user resume data summary.

#### `GET /user/summary`
Get complete user data summary.

### Data Management

#### `DELETE /user/data`
Delete all user data.

## Database Schema

### MongoDB Collections

#### `user_profiles`
```json
{
  "user_id": "user_email_prefix",
  "email": "user@example.com",
  "username": "username",
  "first_name": "John",
  "last_name": "Doe",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_skills`
```json
{
  "user_id": "user_email_prefix",
  "skills": ["Python", "JavaScript", "React"],
  "top_languages": ["Python", "JavaScript"],
  "skill_levels": {"Python": "Advanced", "JavaScript": "Intermediate"},
  "extracted_from": ["resume", "github", "linkedin"],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_projects`
```json
{
  "user_id": "user_email_prefix",
  "projects": [...],
  "github_repos": [...],
  "total_repositories": 25,
  "total_stars": 150,
  "total_forks": 30,
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_experience`
```json
{
  "user_id": "user_email_prefix",
  "experience": [...],
  "linkedin_experience": [...],
  "total_years_experience": 5.5,
  "current_position": "Senior Developer",
  "current_company": "Tech Corp",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_codechef`
```json
{
  "user_id": "user_email_prefix",
  "handle": "username",
  "rating": 1800,
  "stars": "★★★",
  "highest_rating": 1850,
  "global_rank": 1500,
  "country_rank": 100,
  "solved_count": 250,
  "certificates": ["Python", "Algorithms"],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_resume_data`
```json
{
  "user_id": "user_email_prefix",
  "resume_extract": {...},
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### `user_vectors`
```json
{
  "user_id": "user_email_prefix",
  "vector_id": "user_vector_123",
  "vector_data": {"values": [...]},
  "metadata": {...},
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### `user_summaries`
```json
{
  "user_id": "user_email_prefix",
  "profile": {...},
  "skills": {...},
  "projects": {...},
  "experience": {...},
  "codechef": {...},
  "resume": {...},
  "vector_id": "user_vector_123",
  "last_updated": "2024-01-01T00:00:00Z"
}
```

### Pinecone Index

#### Vector Structure
- **Dimension**: 1536 (OpenAI embedding dimension)
- **Metric**: Cosine similarity
- **Metadata**: User ID and additional context

## Environment Variables

```bash
# MongoDB
MONGO_URL=mongodb+srv://username:password@cluster.mongodb.net/database
MONGO_DB_NAME=CareerMentor
MONGO_EXTRACTS_DB_NAME=career_mentor

# Pinecone
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=gcp-starter
PINECONE_INDEX_NAME=career-mentor-vectors

# User Authentication
# No additional environment variables needed for email-based authentication
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements/user_data_requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your actual values
```

3. Start the server:
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## Usage Examples

### Frontend Integration

```javascript
// Extract and store profile data
const response = await fetch('/user/extract-and-store', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-User-Email': userEmail
  },
  body: JSON.stringify({
    linkedin_url: 'https://linkedin.com/in/username',
    github_url: 'https://github.com/username',
    codechef_url: 'https://codechef.com/users/username'
  })
});

// Get user skills
const skillsResponse = await fetch('/user/skills', {
  headers: {
    'X-User-Email': userEmail
  }
});
```

### Python Client

```python
import httpx

async def get_user_data(token: str):
    async with httpx.AsyncClient() as client:
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get user summary
        response = await client.get(
            "http://localhost:8000/user/summary",
            headers=headers
        )
        return response.json()
```

## Security Considerations

1. **Email Validation**: All endpoints validate user email headers
2. **Data Isolation**: User data is isolated by user_id
3. **Input Validation**: All inputs are validated using Pydantic models
4. **Error Handling**: Comprehensive error handling and logging

## Future Enhancements

1. **Vector Search**: Implement similarity search for job matching
2. **Data Analytics**: Add analytics and insights
3. **Data Export**: Allow users to export their data
4. **Privacy Controls**: Add granular privacy settings
5. **Data Versioning**: Track changes to user data over time
