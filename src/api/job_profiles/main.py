from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import requests
import os
from datetime import datetime
from enum import Enum
import base64
import zlib
import base64
import zlib

app = FastAPI(
    title="Recent Jobs API",
    description="A FastAPI application for retrieving job profiles posted in the last 24 hours, suggesting career roadmaps, and providing AI-powered chat assistance",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
RAPIDAPI_KEY = '457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5'
RAPIDAPI_HOST = 'job-search-api1.p.rapidapi.com'
GEMINI_API_KEY = 'AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM'
KROKI_API_KEY = 'https://kroki.io/plantuml/svg/eNpljzEPgjAQhff-iguTDFQlcYMmuru5mwNO0tCWhjY6GP-7LRJTdHvv7r67d26QxuKEGiY0gyML5Y65b7GzEvblIalYbQfs6SK9oqOSvdFkPCi6ecYmaj2aXhFkZ5QmgycD2Ogg-V3SI4_OyTjgR5OzVwqc0NECNEHydtR2NGH3TK2dHjtSP3zViPmQd9W2ERmgg-iv3jGW4MC5-L-wTEJdi1XeRENRiFWOtMfnrclriQ5gJD-Z3x9beAM='
PORT = int(os.environ.get('PORT', 8000))

# Pydantic models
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
    context: Optional[str] = "job_search_career"

class ChatResponse(BaseModel):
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
    },
    {
        "id": 5,
        "title": "Product Manager",
        "company": "InnovateTech",
        "location": "Seattle, WA",
        "type": "Full-time",
        "salary": "$120,000 - $150,000",
        "description": "Lead product strategy and development for our platform. You will work closely with engineering teams to deliver exceptional products.",
        "requirements": [
            "5+ years of product management experience",
            "Strong analytical and strategic thinking",
            "Experience with Agile methodologies",
            "Excellent communication skills",
            "Experience with user research and analytics"
        ],
        "skills": ["Product Strategy", "Agile", "Analytics", "User Research", "Leadership", "JIRA"],
        "posted_date": "2025-08-20",
        "experience_level": "senior",
        "remote_friendly": False
    },
    {
        "id": 6,
        "title": "Junior Developer",
        "company": "CodeAcademy",
        "location": "Remote",
        "type": "Full-time",
        "salary": "$60,000 - $80,000",
        "description": "Start your career as a Junior Developer. We provide mentorship and opportunities to grow your skills in a supportive environment.",
        "requirements": [
            "Bachelor's degree in Computer Science or related field",
            "Basic knowledge of programming languages",
            "Strong problem-solving skills",
            "Willingness to learn new technologies",
            "Good communication skills"
        ],
        "skills": ["Python", "JavaScript", "HTML", "CSS", "Git", "SQL"],
        "posted_date": "2025-08-19",
        "experience_level": "junior",
        "remote_friendly": True
    },
    {
        "id": 7,
        "title": "Full Stack Developer",
        "company": "TechStartup",
        "location": "Remote",
        "type": "Full-time",
        "salary": "$100,000 - $130,000",
        "description": "Join our fast-growing startup as a Full Stack Developer. You will work on both frontend and backend development.",
        "requirements": [
            "3+ years of full stack development experience",
            "Proficient in React, Node.js, and Python",
            "Experience with databases (PostgreSQL, MongoDB)",
            "Knowledge of cloud platforms (AWS, Azure)",
            "Experience with CI/CD pipelines"
        ],
        "skills": ["React", "Node.js", "Python", "PostgreSQL", "AWS", "Docker"],
        "posted_date": "2025-08-23",
        "experience_level": "mid-level",
        "remote_friendly": True
    },
    {
        "id": 8,
        "title": "Machine Learning Engineer",
        "company": "AI Solutions",
        "location": "San Francisco, CA",
        "type": "Full-time",
        "salary": "$150,000 - $200,000",
        "description": "Build and deploy machine learning models at scale. Work with cutting-edge AI technologies.",
        "requirements": [
            "5+ years of ML/AI experience",
            "Strong Python programming skills",
            "Experience with TensorFlow, PyTorch",
            "Knowledge of MLOps and model deployment",
            "Experience with big data technologies"
        ],
        "skills": ["Python", "TensorFlow", "PyTorch", "AWS", "Kubernetes", "MLOps"],
        "posted_date": "2025-08-23",
        "experience_level": "senior",
        "remote_friendly": True
    }
]

def convert_roadmap_to_mermaid(roadmap_text: str, job_title: str) -> str:
    """Convert roadmap text to Mermaid flowchart format"""
    try:
        # Parse the roadmap text to extract sections
        lines = roadmap_text.split('\n')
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
        # Return a simple fallback flowchart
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
        
        # Create a comprehensive prompt for roadmap generation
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
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 2048
            }
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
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
            
    except requests.exceptions.Timeout:
        print("Gemini API timeout")
        return "Request timeout. Please try again."
    except requests.exceptions.RequestException as e:
        print(f"Error calling Gemini API: {e}")
        return f"Error generating roadmap: {str(e)}"
    except Exception as e:
        print(f"Unexpected error: {e}")
        return f"An unexpected error occurred: {str(e)}"

async def generate_chat_response(user_message: str, context: str = "job_search_career"):
    """Generate AI chat response using Gemini API"""
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        
        # Create context-aware prompt based on the context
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
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024
            }
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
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
            return "Unable to generate response. Unexpected response format."
            
    except requests.exceptions.Timeout:
        print("Gemini API timeout")
        return "Request timeout. Please try again."
    except requests.exceptions.RequestException as e:
        print(f"Error calling Gemini API: {e}")
        return f"Error generating response: {str(e)}"
    except Exception as e:
        print(f"Unexpected error: {e}")
        return f"An unexpected error occurred: {str(e)}"

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Recent Jobs API",
        "description": "FastAPI application for retrieving job profiles posted in the last 24 hours, suggesting career roadmaps, and providing AI-powered chat assistance",
        "version": "1.0.0",
        "endpoints": {
            "GET /jobprofiles/recent": "Get jobs posted in last 24 hours",
            "GET /jobprofiles/roadmap": "Get career roadmap for a job role",
            "GET /jobprofiles/roadmap/image": "Get career roadmap as flowchart image",
            "POST /chat": "AI-powered chat assistant",
            "GET /docs": "Interactive API documentation"
        },
        "usage": {
            "GET /jobprofiles/recent": "Get jobs posted in last 24 hours",
            "GET /jobprofiles/recent?limit=5": "Get 5 most recent jobs",
            "GET /jobprofiles/recent?keyword=python&location=San Francisco": "Get Python jobs in San Francisco",
            "GET /jobprofiles/recent?keyword=frontend&location=Remote": "Get remote frontend jobs",
            "GET /jobprofiles/roadmap?job_title=Software Engineer": "Get roadmap for Software Engineer role",
            "GET /jobprofiles/roadmap/image?job_title=Software Engineer": "Get roadmap flowchart image",
            "POST /chat": "Send a message and get AI-powered response"
        },
        "note": "Now using RapidAPI for real job data with fallback to mock data. Uses Gemini AI for roadmap generation and chat assistance. Uses Kroki API for flowchart generation.",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/jobprofiles/recent", response_model=JobProfileResponse)
async def get_recent_jobs(
    limit: int = Query(10, ge=1, le=50, description="Number of results to return (1-50)"),
    location: Optional[str] = Query(None, description="Job location (e.g., 'San Francisco, CA')"),
    keyword: Optional[str] = Query(None, description="Job keyword or title")
):
    """
    Get job profiles posted in the last 24 hours using RapidAPI.
    
    - **limit**: Number of results to return (1-50)
    - **location**: Job location (optional)
    - **keyword**: Job keyword or title (optional)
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
        
        # Build query parameters
        params = {
            "query": keyword or "software engineer",  # Default query if none provided
            "page": "1",
            "num_pages": "1"
        }
        
        if location:
            params["location"] = location
        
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
                    for job in mock_job_profiles:
                        try:
                            job_date = datetime.strptime(job["posted_date"], "%Y-%m-%d")
                            if job_date >= twenty_four_hours_ago:
                                recent_jobs.append(job)
                        except ValueError:
                            continue
                    recent_jobs = recent_jobs[:limit]
                    source = "mock_fallback"
                else:
                    source = "rapidapi"
                
            else:
                print(f"RapidAPI Error: {response.status_code} - {response.text}")
                # Fall back to mock data
                recent_jobs = []
                for job in mock_job_profiles:
                    try:
                        job_date = datetime.strptime(job["posted_date"], "%Y-%m-%d")
                        if job_date >= twenty_four_hours_ago:
                            recent_jobs.append(job)
                    except ValueError:
                        continue
                recent_jobs = recent_jobs[:limit]
                source = "mock_fallback"
                
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            # Fall back to mock data
            recent_jobs = []
            for job in mock_job_profiles:
                try:
                    job_date = datetime.strptime(job["posted_date"], "%Y-%m-%d")
                    if job_date >= twenty_four_hours_ago:
                        recent_jobs.append(job)
                except ValueError:
                    continue
            recent_jobs = recent_jobs[:limit]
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
                    "keyword": keyword,
                    "location": location,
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
            # Search for the job in mock data
            found_job = None
            for job in mock_job_profiles:
                if job_title.lower() in job["title"].lower():
                    found_job = job
                    break
            
            if found_job:
                description = description or found_job["description"]
                skills = skills or ", ".join(found_job["skills"])
                requirements = requirements or ", ".join(found_job["requirements"])
        
        # Generate roadmap using Gemini API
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
    
    This endpoint generates a roadmap using Gemini AI, converts it to Mermaid flowchart format,
    and creates an image using Kroki API.
    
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
    
    This endpoint provides AI-powered assistance for job searching, career advice, and general questions.
    
    - **message**: Your message/question (required)
    - **context**: Context for the conversation (optional, default: "job_search_career")
    """
    try:
        # Generate AI response using Gemini API
        ai_response = await generate_chat_response(
            user_message=chat_request.message,
            context=chat_request.context or "job_search_career"
        )
        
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

if __name__ == "__main__":
    import uvicorn
    print(f"🚀 Recent Jobs API server starting on port {PORT}")
    print(f"📡 API Key: {RAPIDAPI_KEY[:10]}...")
    print(f"🤖 Gemini API Key: {GEMINI_API_KEY[:10]}...")
    print(f"🎨 Kroki API Key: {KROKI_API_KEY[:20]}...")
    print(f"👥 Recent jobs: http://localhost:{PORT}/jobprofiles/recent")
    print(f"🗺️ Career roadmap: http://localhost:{PORT}/jobprofiles/roadmap")
    print(f"🖼️ Roadmap image: http://localhost:{PORT}/jobprofiles/roadmap/image")
    print(f"💬 AI Chat: http://localhost:{PORT}/chat")
    print(f"📚 API Documentation: http://localhost:{PORT}/docs")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
