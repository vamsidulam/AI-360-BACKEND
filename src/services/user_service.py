from typing import Optional, Dict, Any
import httpx
from datetime import datetime

from ..core.database.user_data_repository import user_data_repo
from ..core.models.schemas import (
    UserProfile, UserSkills, UserProjects, UserExperience, 
    UserCodeChefProfile, UserResumeData, UserDataSummary
)
from ..core.config.settings import get_settings


class UserService:
    def __init__(self):
        self.settings = get_settings()

    async def get_user_from_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user information from email (simplified user identification)"""
        try:
            # For now, we'll use email as the primary identifier
            # In a real application, you might want to store user data in a database
            return {
                "user_id": email.split("@")[0],  # Use email prefix as user ID
                "email": email,
                "username": email.split("@")[0],
                "first_name": None,
                "last_name": None
            }
        except Exception as e:
            print(f"Error getting user from email: {e}")
            return None

    async def create_or_update_user_profile(self, user_data: Dict[str, Any]) -> bool:
        """Create or update user profile from user data"""
        try:
            profile = UserProfile(
                user_id=user_data["user_id"],
                email=user_data["email"],
                username=user_data.get("username"),
                first_name=user_data.get("first_name"),
                last_name=user_data.get("last_name")
            )
            
            return await user_data_repo.create_user_profile(profile)
        except Exception as e:
            print(f"Error creating user profile: {e}")
            return False

    async def get_user_data_summary(self, user_id: str) -> Optional[UserDataSummary]:
        """Get complete user data summary"""
        try:
            # Get all user data
            profile = await user_data_repo.get_user_profile(user_id)
            skills = await user_data_repo.get_user_skills(user_id)
            projects = await user_data_repo.get_user_projects(user_id)
            experience = await user_data_repo.get_user_experience(user_id)
            codechef = await user_data_repo.get_codechef_profile(user_id)
            resume = await user_data_repo.get_resume_data(user_id)
            vector = await user_data_repo.get_user_vector(user_id)

            summary = UserDataSummary(
                user_id=user_id,
                profile=profile,
                skills=skills,
                projects=projects,
                experience=experience,
                codechef=codechef,
                resume=resume,
                vector_id=vector.vector_id if vector else None
            )

            return summary
        except Exception as e:
            print(f"Error getting user data summary: {e}")
            return None

    async def store_user_extracted_data(self, user_id: str, extract_response: Any, 
                                      resume_data: Optional[Any] = None) -> bool:
        """Store extracted data for a user"""
        try:
            # Store the extracted data
            success = await user_data_repo.store_extracted_data(
                user_id=user_id,
                extract_response=extract_response,
                resume_data=resume_data
            )

            if success:
                # Update user summary
                summary = await self.get_user_data_summary(user_id)
                if summary:
                    await user_data_repo.update_user_summary(summary)

            return success
        except Exception as e:
            print(f"Error storing user extracted data: {e}")
            return False

    async def get_user_skills_summary(self, user_id: str) -> Dict[str, Any]:
        """Get user skills summary"""
        try:
            skills = await user_data_repo.get_user_skills(user_id)
            if not skills:
                return {
                    "skills": [],
                    "top_languages": [],
                    "total_skills": 0,
                    "sources": []
                }

            return {
                "skills": skills.skills,
                "top_languages": skills.top_languages,
                "total_skills": len(skills.skills),
                "sources": skills.extracted_from
            }
        except Exception as e:
            print(f"Error getting user skills summary: {e}")
            return {
                "skills": [],
                "top_languages": [],
                "total_skills": 0,
                "sources": []
            }

    async def get_user_projects_summary(self, user_id: str) -> Dict[str, Any]:
        """Get user projects summary"""
        try:
            projects = await user_data_repo.get_user_projects(user_id)
            if not projects:
                return {
                    "total_repositories": 0,
                    "total_stars": 0,
                    "total_forks": 0,
                    "repositories": []
                }

            return {
                "total_repositories": projects.total_repositories,
                "total_stars": projects.total_stars,
                "total_forks": projects.total_forks,
                "repositories": [repo.dict() for repo in projects.github_repos]
            }
        except Exception as e:
            print(f"Error getting user projects summary: {e}")
            return {
                "total_repositories": 0,
                "total_stars": 0,
                "total_forks": 0,
                "repositories": []
            }

    async def get_user_codechef_summary(self, user_id: str) -> Dict[str, Any]:
        """Get user CodeChef summary"""
        try:
            codechef = await user_data_repo.get_codechef_profile(user_id)
            if not codechef:
                return {
                    "handle": None,
                    "rating": None,
                    "stars": None,
                    "solved_count": None,
                    "global_rank": None,
                    "country_rank": None
                }

            return {
                "handle": codechef.handle,
                "rating": codechef.rating,
                "stars": codechef.stars,
                "solved_count": codechef.solved_count,
                "global_rank": codechef.global_rank,
                "country_rank": codechef.country_rank,
                "highest_rating": codechef.highest_rating,
                "certificates": codechef.certificates
            }
        except Exception as e:
            print(f"Error getting user CodeChef summary: {e}")
            return {
                "handle": None,
                "rating": None,
                "stars": None,
                "solved_count": None,
                "global_rank": None,
                "country_rank": None
            }

    async def get_user_resume_summary(self, user_id: str) -> Dict[str, Any]:
        """Get user resume summary"""
        try:
            resume = await user_data_repo.get_resume_data(user_id)
            if not resume:
                return {
                    "candidate_name": None,
                    "email": None,
                    "skills": [],
                    "experience": [],
                    "education": [],
                    "projects": [],
                    "languages": []
                }

            resume_data = resume.resume_extract
            return {
                "candidate_name": resume_data.candidate_name,
                "email": resume_data.email,
                "skills": resume_data.skills,
                "experience": resume_data.experience,
                "education": resume_data.education,
                "projects": resume_data.projects,
                "languages": resume_data.languages,
                "certifications": resume_data.certifications,
                "achievements": resume_data.achievements
            }
        except Exception as e:
            print(f"Error getting user resume summary: {e}")
            return {
                "candidate_name": None,
                "email": None,
                "skills": [],
                "experience": [],
                "education": [],
                "projects": [],
                "languages": []
            }


# Initialize user service
user_service = UserService()
