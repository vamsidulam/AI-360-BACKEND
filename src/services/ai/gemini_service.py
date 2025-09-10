"""
Gemini AI Service - Centralized AI functionality for career guidance
"""

import requests
from typing import List, Optional
from datetime import datetime

from ...core.config import get_settings


class GeminiService:
    """Service for interacting with Google Gemini AI"""
    
    def __init__(self):
        self.settings = get_settings()
        self.api_key = 'AIzaSyCnLH8EjsPZ-xpwq-7i8r8pviGxQqL8rYI'  # TODO: Move to config
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"
        
    async def generate_roadmap(
        self, 
        job_title: str, 
        description: str, 
        skills: List[str], 
        requirements: List[str]
    ) -> str:
        """Generate career roadmap using Gemini AI"""
        try:
            url = f"{self.base_url}?key={self.api_key}"
            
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
                
        except requests.exceptions.Timeout:
            print("Gemini API timeout")
            return "Request timeout. Please try again."
        except requests.exceptions.RequestException as e:
            print(f"Error calling Gemini API: {e}")
            return f"Error generating roadmap: {str(e)}"
        except Exception as e:
            print(f"Unexpected error: {e}")
            return f"An unexpected error occurred: {str(e)}"

    async def generate_chat_response(
        self, 
        user_message: str, 
        context: str = "job_search_career"
    ) -> str:
        """Generate AI chat response using Gemini API"""
        try:
            url = f"{self.base_url}?key={self.api_key}"
            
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
