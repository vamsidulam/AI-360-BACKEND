"""
Unified Career Mentor API
Combines both Job Profiles API and Profile Extraction API
"""

from fastapi import FastAPI, HTTPException, Query, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import requests
import os
from datetime import datetime
from enum import Enum
import base64
import zlib
import asyncio
import httpx

# Import from the organized structure
from src.core.config.settings import get_settings
from src.core.models.schemas import (
    ExtractRequest, ExtractResponse, ResumeRequest, ResumeResponse, 
    ResumeExtract, ResumeLinkRequest, UserUpsertRequest
)
from src.core.database.connection import get_database, get_extracts_database
from src.core.database.repositories import upsert_extract, upsert_resume, upsert_user
from src.services.extraction.github import fetch_github_repos
from src.services.extraction.linkedin import fetch_linkedin_profile
from src.services.extraction.codechef import fetch_codechef_stats

# Import user routes
from src.api.user_routes import router as user_router

app = FastAPI(
    title="Career Mentor API - Complete Backend",
    description="A comprehensive FastAPI application for profile extraction, job profiles, AI-powered career guidance, and chat assistance",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Career Mentor API",
        "version": "2.0.0"
    }

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include user routes
app.include_router(user_router)

# Configuration for Job Profiles API
RAPIDAPI_KEY = '457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5'
RAPIDAPI_HOST = 'job-search-api1.p.rapidapi.com'
GEMINI_API_KEY = 'AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM'
KROKI_API_KEY = 'https://kroki.io/plantuml/svg/eNpljzEPgjAQhff-iguTDFQlcYMmuru5mwNO0tCWhjY6GP-7LRJTdHvv7r67d26QxuKEGiY0gyML5Y65b7GzEvblIalYbQfs6SK9oqOSvdFkPCi6ecYmaj2aXhFkZ5QmgycD2Ogg-V3SI4_OyTjgR5OzVwqc0NECNEHydtR2NGH3TK2dHjtSP3zViPmQd9W2ERmgg-iv3jGW4MC5-L-wTEJdi1XeRENRiFWOtMfnrclriQ5gJD-Z3x9beAM='
PORT = int(os.environ.get('PORT', 8000))

# Simple rate limiting for Gemini API
from collections import defaultdict
import time

# Rate limiting storage
gemini_request_times = defaultdict(list)
MAX_REQUESTS_PER_MINUTE = 15  # Conservative limit
RATE_LIMIT_WINDOW = 60  # 60 seconds

def check_rate_limit(client_id: str = "default") -> bool:
    """Check if we're within rate limits for Gemini API"""
    current_time = time.time()
    
    # Clean old requests outside the window
    gemini_request_times[client_id] = [
        req_time for req_time in gemini_request_times[client_id]
        if current_time - req_time < RATE_LIMIT_WINDOW
    ]
    
    # Check if we're under the limit
    if len(gemini_request_times[client_id]) >= MAX_REQUESTS_PER_MINUTE:
        return False
    
    # Add current request
    gemini_request_times[client_id].append(current_time)
    return True

# Job Profiles API Models
class JobProfileResponse(BaseModel):
    success: bool
    data: dict
    message: str
    source: str
    timestamp: str
    note: Optional[str] = None

class RoadmapResponse(BaseModel):
    success: bool
    data: dict
    message: str
    source: str
    timestamp: str
    note: Optional[str] = None

class ChatRequest(BaseModel):
    message: str
    user_email: str
    context: Optional[str] = "job_search_career"

class ChatResponse(BaseModel):
    success: bool
    data: dict
    message: str
    source: str
    timestamp: str
    note: Optional[str] = None

class SuggestedMessagesRequest(BaseModel):
    bot_message: str
    context: Optional[str] = "job_search_career"
    conversation_history: Optional[List[Dict[str, str]]] = []

class SuggestedMessagesResponse(BaseModel):
    success: bool
    data: dict
    message: str
    source: str
    timestamp: str
    note: Optional[str] = None

class RoadmapImageResponse(BaseModel):
    success: bool
    data: dict
    message: str
    source: str
    timestamp: str
    note: Optional[str] = None

# Mock job profiles data
mock_job_profiles = [
    {
        "id": 1,
        "title": "Senior Software Engineer",
        "company": "TechCorp Inc.",
        "location": "San Francisco, CA",
        "type": "Full-time",
        "salary": "$140,000 - $180,000",
        "description": "We are looking for a Senior Software Engineer to join our growing team. You will be responsible for designing, developing, and maintaining high-quality software solutions.",
        "requirements": [
            "5+ years of software development experience",
            "Strong knowledge of Python, JavaScript, and React",
            "Experience with cloud platforms (AWS, GCP)",
            "Excellent problem-solving skills",
            "Experience with microservices architecture"
        ],
        "skills": ["Python", "JavaScript", "React", "AWS", "Docker", "Kubernetes"],
        "posted_date": "2025-08-23",
        "experience_level": "senior",
        "remote_friendly": True
    },
    {
        "id": 2,
        "title": "Frontend Developer",
        "company": "StartupXYZ",
        "location": "Remote",
        "type": "Full-time",
        "salary": "$90,000 - $120,000",
        "description": "Join our dynamic team as a Frontend Developer. You will create beautiful and responsive user interfaces that provide exceptional user experiences.",
        "requirements": [
            "3+ years of frontend development experience",
            "Proficient in React, Vue.js, or Angular",
            "Strong CSS and HTML skills",
            "Experience with responsive design",
            "Knowledge of modern JavaScript (ES6+)"
        ],
        "skills": ["React", "Vue.js", "CSS", "HTML", "JavaScript", "TypeScript"],
        "posted_date": "2025-08-23",
        "experience_level": "mid-level",
        "remote_friendly": True
    },
    {
        "id": 3,
        "title": "Data Scientist",
        "company": "AnalyticsPro",
        "location": "New York, NY",
        "type": "Full-time",
        "salary": "$130,000 - $160,000",
        "description": "Use your data science expertise to drive business decisions. You will work with large datasets to extract insights and build predictive models.",
        "requirements": [
            "Master's degree in Statistics, Computer Science, or related field",
            "3+ years of experience in data science",
            "Proficient in Python, R, and SQL",
            "Experience with machine learning algorithms",
            "Strong statistical analysis skills"
        ],
        "skills": ["Python", "R", "SQL", "Machine Learning", "Statistics", "TensorFlow"],
        "posted_date": "2025-08-21",
        "experience_level": "senior",
        "remote_friendly": False
    },
    {
        "id": 4,
        "title": "DevOps Engineer",
        "company": "CloudTech Solutions",
        "location": "Austin, TX",
        "type": "Full-time",
        "salary": "$110,000 - $140,000",
        "description": "Help us build and maintain our cloud infrastructure. You will be responsible for automating deployment processes and ensuring system reliability.",
        "requirements": [
            "4+ years of DevOps experience",
            "Strong knowledge of AWS, Docker, and Kubernetes",
            "Experience with CI/CD pipelines",
            "Linux system administration skills",
            "Experience with infrastructure as code"
        ],
        "skills": ["AWS", "Docker", "Kubernetes", "Jenkins", "Linux", "Terraform"],
        "posted_date": "2025-08-21",
        "experience_level": "mid-level",
        "remote_friendly": True
    }
]

def convert_roadmap_to_mermaid(roadmap_text: str, job_title: str) -> str:
    """Convert roadmap text to Mermaid flowchart format"""
    try:
        mermaid_lines = [
            "graph TD",
            f"    A[Start: {job_title} Career Path] --> B[Foundation Skills<br/>0-6 months]",
            f"    B --> C[Core Competencies<br/>6-12 months]",
            f"    C --> D[Advanced Skills<br/>1-2 years]",
            f"    D --> E[Specialization Areas<br/>2-3 years]",
            f"    E --> F[Leadership & Growth<br/>3+ years]",
            "",
            "    %% Learning Resources",
            "    B --> G[Learning Resources<br/>Courses, Books, Certifications]",
            "    C --> G",
            "    D --> G",
            "",
            "    %% Practical Projects",
            "    B --> H[Practical Projects<br/>Build Portfolio]",
            "    C --> H",
            "    D --> H",
            "",
            "    %% Networking",
            "    B --> I[Networking & Community<br/>Professional Connections]",
            "    C --> I",
            "    D --> I",
            "    E --> I",
            "",
            "    %% Styling",
            "    classDef startEnd fill:#e1f5fe,stroke:#01579b,stroke-width:2px",
            "    classDef phase fill:#f3e5f5,stroke:#4a148c,stroke-width:2px",
            "    classDef support fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px",
            "",
            "    class A,F startEnd",
            "    class B,C,D,E phase",
            "    class G,H,I support"
        ]
        
        return '\n'.join(mermaid_lines)
        
    except Exception as e:
        print(f"Error converting roadmap to Mermaid: {e}")
        return f"""
graph TD
    A[Start: {job_title} Career Path] --> B[Foundation Skills<br/>0-6 months]
    B --> C[Core Competencies<br/>6-12 months]
    C --> D[Advanced Skills<br/>1-2 years]
    D --> E[Specialization Areas<br/>2-3 years]
    E --> F[Leadership & Growth<br/>3+ years]
    
    classDef startEnd fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef phase fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    
    class A,F startEnd
    class B,C,D,E phase
"""

def generate_kroki_url(mermaid_code: str) -> str:
    """Generate Kroki URL for Mermaid diagram"""
    try:
        # Compress the Mermaid code using zlib
        compressed = zlib.compress(mermaid_code.encode('utf-8'))
        # Encode to base64
        encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
        # Create Kroki URL
        kroki_url = f"https://kroki.io/mermaid/svg/{encoded}"
        return kroki_url
    except Exception as e:
        print(f"Error generating Kroki URL: {e}")
        return None

async def generate_roadmap_with_gemini(job_title: str, description: str, skills: List[str], requirements: List[str]):
    """Generate career roadmap using Gemini API"""
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        
        prompt = f"""
        Based on the following job details, create a detailed career roadmap for someone aspiring to become a {job_title}:

        Job Title: {job_title}
        Description: {description}
        Required Skills: {', '.join(skills)}
        Requirements: {', '.join(requirements)}

        Please provide a structured roadmap with the following sections:
        1. Foundation Skills (0-6 months)
        2. Core Competencies (6-12 months)
        3. Advanced Skills (1-2 years)
        4. Specialization Areas (2-3 years)
        5. Leadership & Growth (3+ years)
        6. Learning Resources (courses, books, certifications)
        7. Practical Projects to build
        8. Networking & Community involvement

        Format the response as a structured roadmap with clear milestones, timeframes, and actionable steps.
        Make it practical and industry-relevant.
        """
        
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 2048
            }
        }
        
        headers = {"Content-Type": "application/json"}
        
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        if response.status_code != 200:
            print(f"Gemini API Error: {response.status_code} - {response.text}")
            return f"Error calling Gemini API: HTTP {response.status_code}"
        
        result = response.json()
        
        if 'candidates' in result and len(result['candidates']) > 0:
            content = result['candidates'][0]['content']['parts'][0]['text']
            return content
        elif 'error' in result:
            print(f"Gemini API Error: {result['error']}")
            return f"Gemini API Error: {result['error'].get('message', 'Unknown error')}"
        else:
            print(f"Unexpected Gemini response: {result}")
            return "Unable to generate roadmap. Unexpected response format."
            
    except Exception as e:
        print(f"Error generating roadmap: {e}")
        return f"An unexpected error occurred: {str(e)}"

async def generate_chat_response(user_message: str, context: str = "job_search_career"):
    """Generate AI chat response using Gemini API with rate limiting and retry logic"""
    import time
    import random
    
    # Fallback responses for when API is rate limited
    fallback_responses = {
        "job_search_career": [
            "I'd be happy to help you with your career questions! Could you please try again in a moment? I'm currently experiencing high demand.",
            "I'm here to support your career journey! Please wait a few seconds and try your question again.",
            "I want to give you the best career advice possible. Could you please try again in 30 seconds?",
            "I'm your career mentor and I'm ready to help! Please try again in a moment.",
            "I'm experiencing high traffic right now. Please try again in a few seconds for personalized career guidance."
        ],
        "general": [
            "I'd be happy to help you! Could you please try again in a moment?",
            "Please wait a few seconds and try your question again.",
            "I'm here to help! Please try again in 30 seconds.",
            "I'm ready to assist you! Please try again in a moment.",
            "I'm experiencing high traffic right now. Please try again in a few seconds."
        ]
    }
    
    max_retries = 3
    base_delay = 2  # Base delay in seconds
    
    for attempt in range(max_retries):
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
            
            if context == "job_search_career":
                system_prompt = """You are a helpful career advisor and job search assistant. You provide practical advice on:
                - Job searching strategies
                - Resume and cover letter tips
                - Interview preparation
                - Career development
                - Industry insights
                - Salary negotiation
                - Professional networking
                - Skill development
                
                Be helpful, encouraging, and provide actionable advice. Keep responses concise but informative."""
            else:
                system_prompt = "You are a helpful AI assistant. Provide clear, accurate, and helpful responses to user questions."
            
            prompt = f"""
            {system_prompt}
            
            User Message: {user_message}
            
            Please provide a helpful and relevant response to the user's message.
            """
            
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": 0.7,
                    "topK": 40,
                    "topP": 0.95,
                    "maxOutputTokens": 1024
                }
            }
            
            headers = {"Content-Type": "application/json"}
            
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            
            # Handle rate limiting (HTTP 429)
            if response.status_code == 429:
                print(f"Rate limited by Gemini API (attempt {attempt + 1}/{max_retries})")
                if attempt < max_retries - 1:
                    # Exponential backoff with jitter
                    delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
                    print(f"Waiting {delay:.2f} seconds before retry...")
                    await asyncio.sleep(delay)
                    continue
                else:
                    # Last attempt failed, return fallback response
                    fallback_list = fallback_responses.get(context, fallback_responses["general"])
                    return random.choice(fallback_list)
            
            # Handle other HTTP errors
            if response.status_code != 200:
                print(f"Gemini API Error: {response.status_code} - {response.text}")
                if response.status_code == 429:
                    fallback_list = fallback_responses.get(context, fallback_responses["general"])
                    return random.choice(fallback_list)
                return f"Error calling Gemini API: HTTP {response.status_code}"
            
            result = response.json()
            
            if 'candidates' in result and len(result['candidates']) > 0:
                content = result['candidates'][0]['content']['parts'][0]['text']
                return content
            elif 'error' in result:
                print(f"Gemini API Error: {result['error']}")
                error_message = result['error'].get('message', 'Unknown error')
                if 'quota' in error_message.lower() or 'rate' in error_message.lower():
                    fallback_list = fallback_responses.get(context, fallback_responses["general"])
                    return random.choice(fallback_list)
                return f"Gemini API Error: {error_message}"
            else:
                print(f"Unexpected Gemini response: {result}")
                return "Unable to generate response. Unexpected response format."
                
        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}/{max_retries}")
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
                await asyncio.sleep(delay)
                continue
            else:
                fallback_list = fallback_responses.get(context, fallback_responses["general"])
                return random.choice(fallback_list)
                
        except Exception as e:
            print(f"Error generating chat response (attempt {attempt + 1}): {e}")
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
                await asyncio.sleep(delay)
                continue
            else:
                fallback_list = fallback_responses.get(context, fallback_responses["general"])
                return random.choice(fallback_list)
    
    # If all retries failed, return a fallback response
    fallback_list = fallback_responses.get(context, fallback_responses["general"])
    return random.choice(fallback_list)

async def generate_suggested_messages(bot_message: str, context: str = "job_search_career", conversation_history: List[Dict[str, str]] = []):
    """Generate suggested messages based on bot response using Gemini API with rate limiting"""
    import random
    
    # Default fallback suggestions
    default_suggestions = ["Tell me more", "How do I get started?", "What's next?"]
    
    # Context-specific suggestions
    career_suggestions = [
        "Tell me more about that",
        "How do I get started?",
        "What skills do I need?",
        "Show me job opportunities",
        "Create a learning plan",
        "Help with my resume",
        "Interview tips",
        "Salary negotiation advice"
    ]
    
    max_retries = 2  # Fewer retries for suggestions since they're less critical
    base_delay = 1
    
    for attempt in range(max_retries):
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
            
            # Build conversation context
            conversation_context = ""
            if conversation_history:
                conversation_context = "\n".join([
                    f"User: {msg.get('user', '')}\nBot: {msg.get('bot', '')}" 
                    for msg in conversation_history[-3:]  # Last 3 exchanges
                ])
            
            prompt = f"""
            You are an AI career mentor. Based on the bot's response below, generate 3-5 relevant suggested messages that a user might want to ask next.
            
            Context: {context}
            
            Recent conversation:
            {conversation_context}
            
            Bot's latest response: {bot_message}
            
            Generate 3-5 short, relevant suggested messages (max 50 characters each) that users can click to continue the conversation.
            These should be natural follow-up questions or requests based on what the bot just said.
            
            Examples of good suggestions:
            - "Tell me more about that"
            - "How do I get started?"
            - "What skills do I need?"
            - "Show me job opportunities"
            - "Create a learning plan"
            
            Return only the suggested messages, one per line, without numbering or bullet points.
            """
            
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": 0.8,
                    "topK": 40,
                    "topP": 0.95,
                    "maxOutputTokens": 512
                }
            }
            
            headers = {"Content-Type": "application/json"}
            
            response = requests.post(url, json=payload, headers=headers, timeout=20)
            
            # Handle rate limiting (HTTP 429)
            if response.status_code == 429:
                print(f"Rate limited by Gemini API for suggestions (attempt {attempt + 1}/{max_retries})")
                if attempt < max_retries - 1:
                    delay = base_delay * (2 ** attempt) + random.uniform(0, 0.5)
                    await asyncio.sleep(delay)
                    continue
                else:
                    # Return context-appropriate fallback suggestions
                    if context == "job_search_career":
                        return random.sample(career_suggestions, min(3, len(career_suggestions)))
                    return default_suggestions
            
            # Handle other HTTP errors
            if response.status_code != 200:
                print(f"Gemini API Error for suggestions: {response.status_code} - {response.text}")
                if context == "job_search_career":
                    return random.sample(career_suggestions, min(3, len(career_suggestions)))
                return default_suggestions
            
            result = response.json()
            
            if 'candidates' in result and len(result['candidates']) > 0:
                content = result['candidates'][0]['content']['parts'][0]['text']
                # Split by lines and clean up
                suggestions = [line.strip() for line in content.split('\n') if line.strip()]
                # Limit to 5 suggestions and ensure they're not too long
                suggestions = [s[:50] for s in suggestions[:5]]
                return suggestions if suggestions else default_suggestions
            elif 'error' in result:
                print(f"Gemini API Error for suggestions: {result['error']}")
                error_message = result['error'].get('message', 'Unknown error')
                if 'quota' in error_message.lower() or 'rate' in error_message.lower():
                    if context == "job_search_career":
                        return random.sample(career_suggestions, min(3, len(career_suggestions)))
                    return default_suggestions
                return default_suggestions
            else:
                return default_suggestions
                
        except requests.exceptions.Timeout:
            print(f"Timeout on suggestions attempt {attempt + 1}/{max_retries}")
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt) + random.uniform(0, 0.5)
                await asyncio.sleep(delay)
                continue
            else:
                if context == "job_search_career":
                    return random.sample(career_suggestions, min(3, len(career_suggestions)))
                return default_suggestions
                
        except Exception as e:
            print(f"Error generating suggested messages (attempt {attempt + 1}): {e}")
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt) + random.uniform(0, 0.5)
                await asyncio.sleep(delay)
                continue
            else:
                if context == "job_search_career":
                    return random.sample(career_suggestions, min(3, len(career_suggestions)))
                return default_suggestions
    
    # If all retries failed, return context-appropriate fallback suggestions
    if context == "job_search_career":
        return random.sample(career_suggestions, min(3, len(career_suggestions)))
    return default_suggestions

# ==================== ENDPOINTS ====================

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Career Mentor API - Complete Backend",
        "description": "Comprehensive API for profile extraction, job profiles, AI-powered career guidance, and chat assistance",
        "version": "2.0.0",
        "endpoints": {
            "Profile Extraction": {
                "POST /extract": "Extract LinkedIn, GitHub, CodeChef profiles",
                "POST /extract-resume": "Process resume files",
                "POST /extract-resume-link": "Process resume from Google Drive",
                "POST /users/upsert": "User data management",
                "GET /health": "Health check"
            },
            "Job Profiles & AI": {
                "GET /jobprofiles/recent": "Get latest jobs from India (last 24 hours)",
                "GET /jobprofiles/recent?limit=5": "Get 5 latest jobs from India",
                "GET /jobprofiles/roadmap": "Generate AI-powered career roadmap",
                "GET /jobprofiles/roadmap/image": "Get career roadmap as flowchart image",
                "POST /chat": "AI-powered chat assistant",
                "POST /suggested-messages": "Generate suggested messages based on bot response"
            },
            "Documentation": {
                "GET /docs": "Interactive API documentation",
                "GET /redoc": "Alternative API documentation"
            }
        },
        "note": "Unified API combining profile extraction and AI features",
        "timestamp": datetime.now().isoformat()
    }

# ==================== PROFILE EXTRACTION ENDPOINTS ====================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/extract", response_model=ExtractResponse)
async def extract(request: ExtractRequest):
    """
    Extract profile data from LinkedIn, GitHub, and CodeChef URLs
    
    - **linkedin_url**: LinkedIn profile URL (optional)
    - **github_url**: GitHub profile URL (optional)  
    - **codechef_url**: CodeChef profile URL (optional)
    """
    settings = get_settings()
    
    async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
        tasks = []
        
        if request.linkedin_url:
            tasks.append(fetch_linkedin_profile(request.linkedin_url))
        else:
            tasks.append(asyncio.create_task(asyncio.sleep(0)))
            
        if request.github_url:
            tasks.append(fetch_github_repos(request.github_url, client))
        else:
            tasks.append(asyncio.create_task(asyncio.sleep(0)))
            
        if request.codechef_url:
            tasks.append(fetch_codechef_stats(request.codechef_url, client))
        else:
            tasks.append(asyncio.create_task(asyncio.sleep(0)))
        
        linkedin_res, github_res, codechef_res = await asyncio.gather(*tasks)
    
    database_status = "Data not stored in database"
    if settings.mongo_url:
        try:
            await upsert_extract(
                linkedin_url=request.linkedin_url,
                github_url=request.github_url,
                codechef_url=request.codechef_url,
                linkedin_data=linkedin_res,
                github_data=github_res,
                codechef_data=codechef_res
            )
            database_status = "Data successfully posted to MongoDB database CareerMentor in Extracts collection"
        except Exception as e:
            database_status = f"❌ Error storing data in MongoDB: {e}"
    
    return ExtractResponse(
        linkedin=linkedin_res.model_dump() if linkedin_res else None,
        github_repos=github_res,
        codechef=codechef_res.model_dump() if codechef_res else None,
        message="Profile data extracted and processed successfully!",
        database_status=database_status
    )

@app.post("/extract-resume", response_model=ResumeResponse)
async def extract_resume(request: ResumeRequest):
    """
    Process and extract data from resume files
    
    - **resume_file**: Base64 encoded resume file or Google Drive link
    - **file_type**: File type (pdf, docx, txt)
    - **candidate_name**: Candidate name (optional)
    - **email**: Candidate email (optional)
    """
    # This would need the resume extraction service implementation
    # For now, return a placeholder response
    return ResumeResponse(
        resume_data=ResumeExtract(
            candidate_name=request.candidate_name,
            email=request.email,
            file_type=request.file_type,
            extracted_at=datetime.utcnow().isoformat(),
            skills=["Python", "JavaScript", "React"],
            experience=[],
            education=[],
            certifications=[],
            languages=[],
            projects=[],
            achievements=[]
        ),
        message="Resume extraction endpoint - implementation needed",
        database_status="Not implemented yet"
    )

@app.post("/extract-resume-link", response_model=ResumeResponse)
async def extract_resume_from_link(request: ResumeLinkRequest):
    """
    Process resume from Google Drive link
    
    - **drive_url**: Google Drive file URL
    - **candidate_name**: Candidate name (optional)
    - **email**: Candidate email (optional)
    """
    # Placeholder implementation
    return ResumeResponse(
        resume_data=ResumeExtract(
            candidate_name=request.candidate_name,
            email=request.email,
            file_type="pdf",
            extracted_at=datetime.utcnow().isoformat(),
            skills=["Python", "JavaScript"],
            experience=[],
            education=[],
            certifications=[],
            languages=[],
            projects=[],
            achievements=[]
        ),
        message="Resume link extraction endpoint - implementation needed",
        database_status="Not implemented yet"
    )

@app.post("/users/upsert")
async def upsert_user_endpoint(request: UserUpsertRequest):
    """
    Upsert user data
    
    Expected request format:
    {
        "user_data": {
            "email": "user@example.com",
            "name": "John Doe",
            "skills": ["Python", "JavaScript"],
            "experience": [...],
            "education": [...],
            // ... any other user data fields
        }
    }
    
    - **user_data**: User data dictionary to store (must contain email field)
    """
    settings = get_settings()
    
    if not settings.mongo_url:
        raise HTTPException(status_code=500, detail="MongoDB not configured")
    
    try:
        # Validate that user_data contains required fields
        if not request.user_data:
            raise HTTPException(status_code=400, detail="user_data is required")
        
        if not request.user_data.get("email"):
            raise HTTPException(status_code=400, detail="email field is required in user_data")
        
        result = await upsert_user(request.user_data)
        return {
            "success": True,
            "message": "User data upserted successfully", 
            "result": result,
            "user_email": request.user_data.get("email")
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error upserting user: {e}")


@app.post("/users/upsert-direct")
async def upsert_user_direct_endpoint(user_data: Dict[str, Any]):
    """
    Upsert user data directly (alternative to /users/upsert)
    
    Expected request format:
    {
        "email": "user@example.com",
        "name": "John Doe",
        "skills": ["Python", "JavaScript"],
        "experience": [...],
        "education": [...],
        // ... any other user data fields
    }
    
    This endpoint accepts user data directly without wrapping it in a user_data field.
    """
    settings = get_settings()
    
    if not settings.mongo_url:
        raise HTTPException(status_code=500, detail="MongoDB not configured")
    
    try:
        # Validate that user_data contains required fields
        if not user_data:
            raise HTTPException(status_code=400, detail="Request body is required")
        
        if not user_data.get("email"):
            raise HTTPException(status_code=400, detail="email field is required")
        
        result = await upsert_user(user_data)
        return {
            "success": True,
            "message": "User data upserted successfully", 
            "result": result,
            "user_email": user_data.get("email")
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error upserting user: {e}")


# ==================== JOB PROFILES & AI ENDPOINTS ====================

@app.get("/jobprofiles/recent", response_model=JobProfileResponse)
async def get_recent_jobs(
    limit: int = Query(10, ge=1, le=50, description="Number of results to return (1-50)")
):
    """
    Get the latest job profiles posted in the last 24 hours from India.
    
    Returns the most recent job postings from India.
    
    - **limit**: Number of results to return (1-50, default: 10)
    
    Examples:
    - GET /jobprofiles/recent - Get 10 latest jobs from India
    - GET /jobprofiles/recent?limit=5 - Get 5 latest jobs from India
    """
    try:
        from datetime import timedelta
        
        # Calculate 24 hours ago
        current_time = datetime.now()
        twenty_four_hours_ago = current_time - timedelta(hours=24)
        
        # Prepare RapidAPI request
        url = "https://job-search-api1.p.rapidapi.com/search"
        
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": RAPIDAPI_HOST
        }
        
        # Build query parameters - always search for jobs in India
        params = {
            "query": "jobs",  # Broad search for latest jobs
            "location": "India",  # Always search in India
            "page": "1",
            "num_pages": "1"
        }
        
        try:
            # Make API request to RapidAPI
            response = requests.get(url, headers=headers, params=params, timeout=30)
            
            if response.status_code == 200:
                api_data = response.json()
                
                # Extract job data from API response
                jobs_data = api_data.get("data", [])
                
                # Transform API data to match our expected format
                recent_jobs = []
                for job in jobs_data[:limit]:
                    try:
                        # Parse job posting date
                        job_date_str = job.get("job_posted_at_datetime_utc", "")
                        if job_date_str:
                            # Try different date formats
                            try:
                                job_date = datetime.fromisoformat(job_date_str.replace('Z', '+00:00'))
                            except:
                                try:
                                    job_date = datetime.strptime(job_date_str, "%Y-%m-%d")
                                except:
                                    job_date = current_time  # Default to current time if parsing fails
                        else:
                            job_date = current_time
                        
                        # Check if job is from last 24 hours
                        if job_date >= twenty_four_hours_ago:
                            transformed_job = {
                                "id": job.get("job_id", len(recent_jobs) + 1),
                                "title": job.get("job_title", "Unknown Title"),
                                "company": job.get("employer_name", "Unknown Company"),
                                "location": job.get("job_city", "") + ", " + job.get("job_state", "") if job.get("job_city") else job.get("job_state", "Remote"),
                                "type": job.get("job_employment_type", "Full-time"),
                                "salary": job.get("job_salary", "Not specified"),
                                "description": job.get("job_description", "No description available"),
                                "requirements": [],  # API doesn't provide structured requirements
                                "skills": [],  # API doesn't provide structured skills
                                "posted_date": job_date.strftime("%Y-%m-%d"),
                                "experience_level": "mid-level",  # Default, API doesn't provide this
                                "remote_friendly": "remote" in job.get("job_title", "").lower() or "remote" in job.get("job_description", "").lower(),
                                "job_url": job.get("job_google_link", ""),
                                "company_logo": job.get("employer_logo", ""),
                                "job_highlights": job.get("job_highlights", {}),
                                "job_benefits": job.get("job_benefits", []),
                                "job_required_skills": job.get("job_required_skills", []),
                                "job_required_qualifications": job.get("job_required_qualifications", [])
                            }
                            recent_jobs.append(transformed_job)
                    except Exception as job_error:
                        print(f"Error processing job: {job_error}")
                        continue
                
                # If no recent jobs from API, fall back to mock data
                if not recent_jobs:
                    print("No recent jobs found from API, using mock data as fallback")
                    # Always return some mock data regardless of date
                    recent_jobs = mock_job_profiles[:limit]
                    source = "mock_fallback"
                else:
                    source = "rapidapi"
                
            else:
                print(f"RapidAPI Error: {response.status_code} - {response.text}")
                # Fall back to mock data
                recent_jobs = mock_job_profiles[:limit]
                source = "mock_fallback"
                
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            # Fall back to mock data
            recent_jobs = mock_job_profiles[:limit]
            source = "mock_fallback"
        
        return JobProfileResponse(
            success=True,
            data={
                "profiles": recent_jobs,
                "total": len(recent_jobs),
                "timeframe": "last_24_hours",
                "current_time": current_time.isoformat(),
                "twenty_four_hours_ago": twenty_four_hours_ago.isoformat(),
                "api_source": source,
                "query_params": {
                    "location": "India",
                    "limit": limit
                }
            },
            message=f"Found {len(recent_jobs)} jobs posted in the last 24 hours",
            source=source,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/jobprofiles/roadmap", response_model=RoadmapResponse)
async def get_job_roadmap(
    job_title: str = Query(..., description="Job title to generate roadmap for"),
    description: Optional[str] = Query(None, description="Job description"),
    skills: Optional[str] = Query(None, description="Comma-separated list of skills"),
    requirements: Optional[str] = Query(None, description="Comma-separated list of requirements")
):
    """
    Generate a career roadmap for a specific job role using Gemini AI.
    
    - **job_title**: Job title to generate roadmap for (required)
    - **description**: Job description (optional)
    - **skills**: Comma-separated list of skills (optional)
    - **requirements**: Comma-separated list of requirements (optional)
    """
    try:
        # If description, skills, or requirements are not provided, try to find them in mock data
        if not description or not skills or not requirements:
            found_job = None
            for job in mock_job_profiles:
                if job_title.lower() in job["title"].lower():
                    found_job = job
                    break
            
            if found_job:
                description = description or found_job["description"]
                skills = skills or ", ".join(found_job["skills"])
                requirements = requirements or ", ".join(found_job["requirements"])
        
        roadmap = await generate_roadmap_with_gemini(
            job_title=job_title,
            description=description or "No description provided",
            skills=skills.split(", ") if skills else [],
            requirements=requirements.split(", ") if requirements else []
        )
        
        return RoadmapResponse(
            success=True,
            data={
                "job_title": job_title,
                "roadmap": roadmap,
                "generated_at": datetime.now().isoformat(),
                "ai_model": "Gemini Pro",
                "input_data": {
                    "description": description,
                    "skills": skills,
                    "requirements": requirements
                }
            },
            message=f"Career roadmap generated successfully for {job_title}",
            source="gemini_ai",
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/jobprofiles/roadmap/image", response_model=RoadmapImageResponse)
async def get_job_roadmap_image(
    job_title: str = Query(..., description="Job title to generate roadmap image for"),
    description: Optional[str] = Query(None, description="Job description"),
    skills: Optional[str] = Query(None, description="Comma-separated list of skills"),
    requirements: Optional[str] = Query(None, description="Comma-separated list of requirements")
):
    """
    Generate a career roadmap flowchart image for a specific job role.
    
    - **job_title**: Job title to generate roadmap for (required)
    - **description**: Job description (optional)
    - **skills**: Comma-separated list of skills (optional)
    - **requirements**: Comma-separated list of requirements (optional)
    """
    try:
        # First, get the roadmap text
        roadmap_response = await get_job_roadmap(
            job_title=job_title,
            description=description,
            skills=skills,
            requirements=requirements
        )
        
        roadmap_text = roadmap_response.data["roadmap"]
        
        # Convert roadmap to Mermaid format
        mermaid_code = convert_roadmap_to_mermaid(roadmap_text, job_title)
        
        # Generate Kroki URL for the image
        kroki_url = generate_kroki_url(mermaid_code)
        
        if not kroki_url:
            raise HTTPException(status_code=500, detail="Failed to generate flowchart image")
        
        return RoadmapImageResponse(
            success=True,
            data={
                "job_title": job_title,
                "roadmap_text": roadmap_text,
                "mermaid_code": mermaid_code,
                "flowchart_image_url": kroki_url,
                "generated_at": datetime.now().isoformat(),
                "ai_model": "Gemini Pro",
                "image_service": "Kroki API",
                "input_data": {
                    "description": description,
                    "skills": skills,
                    "requirements": requirements
                }
            },
            message=f"Career roadmap flowchart image generated successfully for {job_title}",
            source="gemini_ai_kroki",
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat", response_model=ChatResponse)
async def chat_with_ai(chat_request: ChatRequest):
    """
    Send a message and get an AI-powered response.
    
    - **message**: Your message/question (required)
    - **user_email**: User's email address (required)
    - **context**: Context for the conversation (optional, default: "job_search_career")
    """
    try:
        # Check rate limiting
        if not check_rate_limit("chat"):
            return ChatResponse(
                success=True,
                data={
                    "user_message": chat_request.message,
                    "ai_response": "I'm experiencing high traffic right now. Please try again in 30-60 seconds for personalized career guidance.",
                    "context": chat_request.context or "job_search_career",
                    "generated_at": datetime.now().isoformat(),
                    "ai_model": "Rate Limited"
                },
                message="Rate limited - please try again",
                source="rate_limiter",
                timestamp=datetime.now().isoformat()
            )
        
        ai_response = await generate_chat_response(
            user_message=chat_request.message,
            context=chat_request.context or "job_search_career"
        )
        
        # Save chat message to Pinecone/MongoDB
        try:
            from .core.database.chat_repository import ChatRepository
            chat_repo = ChatRepository()
            await chat_repo.save_chat_message(
                user_email=chat_request.user_email,
                message=chat_request.message,
                response=ai_response,
                context=chat_request.context or "job_search_career"
            )
        except Exception as save_error:
            print(f"Error saving chat message: {save_error}")
            # Continue even if saving fails
        
        return ChatResponse(
            success=True,
            data={
                "user_message": chat_request.message,
                "ai_response": ai_response,
                "context": chat_request.context or "job_search_career",
                "generated_at": datetime.now().isoformat(),
                "ai_model": "Gemini Pro"
            },
            message="AI response generated successfully",
            source="gemini_ai",
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Chat Management Endpoints
@app.get("/chats/{user_email}", response_model=dict)
async def get_user_chats(user_email: str, limit: int = Query(50, ge=1, le=100)):
    """
    Get chat history for a specific user.
    
    - **user_email**: User's email address
    - **limit**: Number of chat messages to return (1-100, default: 50)
    """
    try:
        from .core.database.chat_repository import ChatRepository
        chat_repo = ChatRepository()
        chats = await chat_repo.get_user_chats(user_email, limit)
        
        return {
            "success": True,
            "data": {
                "chats": chats,
                "total": len(chats),
                "user_email": user_email
            },
            "message": f"Retrieved {len(chats)} chat messages for {user_email}",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chats/{user_email}/search", response_model=dict)
async def search_user_chats(
    user_email: str, 
    query: str = Query(..., description="Search query"),
    limit: int = Query(10, ge=1, le=50)
):
    """
    Search through user's chat messages.
    
    - **user_email**: User's email address
    - **query**: Search query
    - **limit**: Number of results to return (1-50, default: 10)
    """
    try:
        from .core.database.chat_repository import ChatRepository
        chat_repo = ChatRepository()
        chats = await chat_repo.search_user_chats(user_email, query, limit)
        
        return {
            "success": True,
            "data": {
                "chats": chats,
                "total": len(chats),
                "user_email": user_email,
                "query": query
            },
            "message": f"Found {len(chats)} chat messages matching '{query}' for {user_email}",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/chats/{user_email}", response_model=dict)
async def delete_user_chats(user_email: str):
    """
    Delete all chat messages for a user.
    
    - **user_email**: User's email address
    """
    try:
        from .core.database.chat_repository import ChatRepository
        chat_repo = ChatRepository()
        success = await chat_repo.delete_user_chats(user_email)
        
        if success:
            return {
                "success": True,
                "message": f"All chat messages deleted for {user_email}",
                "timestamp": datetime.now().isoformat()
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to delete chat messages")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Resume Data Endpoints
class ResumeDataRequest(BaseModel):
    user_email: str
    resume_data: Dict[str, Any]

@app.post("/resume-data", response_model=dict)
async def save_resume_data(resume_request: ResumeDataRequest):
    """
    Save resume data (skills, education, certifications, projects, email, phone) to Pinecone.
    
    - **user_email**: User's email address
    - **resume_data**: Complete resume data object
    """
    try:
        from .core.database.chat_repository import ChatRepository
        chat_repo = ChatRepository()
        success = await chat_repo.save_resume_data(resume_request.user_email, resume_request.resume_data)
        
        if success:
            return {
                "success": True,
                "message": "Resume data saved successfully",
                "timestamp": datetime.now().isoformat()
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to save resume data")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/resume-data/{user_email}", response_model=dict)
async def get_user_resume_data(user_email: str):
    """
    Retrieve resume data for a specific user.
    
    - **user_email**: User's email address
    """
    try:
        from .core.database.chat_repository import ChatRepository
        chat_repo = ChatRepository()
        resume_data = await chat_repo.get_user_resume_data(user_email)
        
        if resume_data:
            return {
                "success": True,
                "data": {
                    "resume_data": resume_data
                },
                "message": "Resume data retrieved successfully",
                "timestamp": datetime.now().isoformat()
            }
        else:
            return {
                "success": True,
                "data": {
                    "resume_data": None
                },
                "message": "No resume data found for user",
                "timestamp": datetime.now().isoformat()
            }
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/suggested-messages", response_model=SuggestedMessagesResponse)
async def get_suggested_messages(request: SuggestedMessagesRequest):
    """
    Generate suggested messages based on bot response.
    
    - **bot_message**: The bot's latest response message (required)
    - **context**: Context for the conversation (optional, default: "job_search_career")
    - **conversation_history**: Recent conversation history (optional)
    """
    try:
        # Check rate limiting (separate from chat to allow some suggestions even when chat is limited)
        if not check_rate_limit("suggestions"):
            # Return default suggestions when rate limited
            default_suggestions = ["Tell me more", "How do I get started?", "What's next?"]
            if request.context == "job_search_career":
                career_suggestions = [
                    "Tell me more about that",
                    "How do I get started?",
                    "What skills do I need?",
                    "Show me job opportunities",
                    "Create a learning plan"
                ]
                default_suggestions = career_suggestions[:3]
            
            return SuggestedMessagesResponse(
                success=True,
                data={
                    "bot_message": request.bot_message,
                    "suggested_messages": default_suggestions,
                    "context": request.context or "job_search_career",
                    "generated_at": datetime.now().isoformat(),
                    "ai_model": "Rate Limited"
                },
                message="Rate limited - using default suggestions",
                source="rate_limiter",
                timestamp=datetime.now().isoformat()
            )
        
        suggested_messages = await generate_suggested_messages(
            bot_message=request.bot_message,
            context=request.context or "job_search_career",
            conversation_history=request.conversation_history or []
        )
        
        return SuggestedMessagesResponse(
            success=True,
            data={
                "bot_message": request.bot_message,
                "suggested_messages": suggested_messages,
                "context": request.context or "job_search_career",
                "generated_at": datetime.now().isoformat(),
                "ai_model": "Gemini Pro"
            },
            message="Suggested messages generated successfully",
            source="gemini_ai",
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print(f"🚀 Career Mentor API server starting on port {PORT}")
    print(f"📡 Profile Extraction: http://localhost:{PORT}/extract")
    print(f"📊 Job Profiles: http://localhost:{PORT}/jobprofiles/recent")
    print(f"🗺️ Career Roadmap: http://localhost:{PORT}/jobprofiles/roadmap")
    print(f"🖼️ Roadmap Image: http://localhost:{PORT}/jobprofiles/roadmap/image")
    print(f"💬 AI Chat: http://localhost:{PORT}/chat")
    print(f"💡 Suggested Messages: http://localhost:{PORT}/suggested-messages")
    print(f"📚 API Documentation: http://localhost:{PORT}/docs")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
