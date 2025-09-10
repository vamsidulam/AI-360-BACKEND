from typing import Optional, Dict, Any, List
from datetime import datetime
import pinecone
from motor.motor_asyncio import AsyncIOMotorDatabase

from ..models.schemas import (
    UserProfile, UserSkills, UserProjects, UserExperience,
    UserCodeChefProfile, UserResumeData, UserDataSummary, UserVector
)
from .connection import get_database, get_extracts_database
from ..config.settings import get_settings


class UserDataRepository:
    def __init__(self):
        self.settings = get_settings()
        self.db = get_database()
        self.extracts_db = get_extracts_database()
        
        # Initialize Pinecone
        if self.settings.pinecone_api_key:
            try:
                self.pinecone_client = pinecone.Pinecone(
                    api_key=self.settings.pinecone_api_key
                )
                # Check if index exists before trying to connect
                if self.settings.pinecone_index_name in self.pinecone_client.list_indexes().names():
                    self.pinecone_index = self.pinecone_client.Index(self.settings.pinecone_index_name)
                else:
                    print(f"Pinecone index '{self.settings.pinecone_index_name}' not found")
                    self.pinecone_index = None
            except Exception as e:
                print(f"Error initializing Pinecone: {e}")
                self.pinecone_client = None
                self.pinecone_index = None
        else:
            self.pinecone_client = None
            self.pinecone_index = None

    async def create_user_profile(self, profile: UserProfile) -> bool:
        """Create or update user profile"""
        try:
            profile_data = profile.model_dump()
            profile_data["created_at"] = datetime.utcnow()
            profile_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_profiles.update_one(
                {"user_id": profile.user_id},
                {"$set": profile_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error creating user profile: {e}")
            return False

    async def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """Get user profile by user_id"""
        try:
            doc = await self.db.user_profiles.find_one({"user_id": user_id})
            if doc:
                return UserProfile(**doc)
            return None
        except Exception as e:
            print(f"Error getting user profile: {e}")
            return None

    async def store_extracted_data(self, user_id: str, extract_response: Any, 
                                 resume_data: Optional[Any] = None) -> bool:
        """Store extracted data in DataExtracts collection and create vector embeddings"""
        try:
            # Get user profile for basic info
            user_profile = await self.get_user_profile(user_id)
            
            # Prepare data for DataExtracts collection
            data_extract = {
                "user_id": user_id,
                "username": user_profile.username if user_profile else "",
                "email": user_profile.email if user_profile else "",
                "phone": "",  # Will be populated from resume or user input
                "skills": [],
                "education": [],
                "projects": [],
                "experience": [],
                "certifications": [],
                "linkedin_url": "",
                "codechef_url": "",
                "github_url": "",
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
            
            # Extract skills from multiple sources
            if extract_response and hasattr(extract_response, 'skills') and extract_response.skills:
                data_extract["skills"].extend(extract_response.skills.skills or [])
                data_extract["skills"].extend(extract_response.skills.top_languages or [])
            
            # Extract projects from GitHub
            if extract_response and hasattr(extract_response, 'github') and extract_response.github:
                for repo in extract_response.github.github_repos:
                    project_info = {
                        "name": repo.name,
                        "description": repo.description or "",
                        "language": repo.language or "",
                        "url": repo.html_url,
                        "stars": repo.stargazers_count,
                        "forks": repo.forks_count
                    }
                    data_extract["projects"].append(project_info)
            
            # Extract experience from LinkedIn
            if extract_response and hasattr(extract_response, 'linkedin') and extract_response.linkedin:
                if extract_response.linkedin.experience:
                    data_extract["experience"].extend(extract_response.linkedin.experience)
                if extract_response.linkedin.certifications:
                    data_extract["certifications"].extend(extract_response.linkedin.certifications)
            
            # Extract CodeChef data
            if extract_response and hasattr(extract_response, 'codechef') and extract_response.codechef:
                codechef_info = {
                    "handle": extract_response.codechef.handle,
                    "rating": extract_response.codechef.rating,
                    "stars": extract_response.codechef.stars,
                    "highest_rating": extract_response.codechef.highest_rating,
                    "global_rank": extract_response.codechef.global_rank,
                    "country_rank": extract_response.codechef.country_rank,
                    "solved_count": extract_response.codechef.solved_count
                }
                data_extract["codechef_data"] = codechef_info
                if extract_response.codechef.certificates:
                    data_extract["certifications"].extend(extract_response.codechef.certificates)
            
            # Extract resume data
            if resume_data:
                if hasattr(resume_data, 'skills') and resume_data.skills:
                    data_extract["skills"].extend(resume_data.skills)
                if hasattr(resume_data, 'education') and resume_data.education:
                    data_extract["education"].extend(resume_data.education)
                if hasattr(resume_data, 'experience') and resume_data.experience:
                    data_extract["experience"].extend(resume_data.experience)
                if hasattr(resume_data, 'certifications') and resume_data.certifications:
                    data_extract["certifications"].extend(resume_data.certifications)
                if hasattr(resume_data, 'candidate_name') and resume_data.candidate_name:
                    data_extract["username"] = resume_data.candidate_name
                if hasattr(resume_data, 'email') and resume_data.email:
                    data_extract["email"] = resume_data.email
            
            # Store URLs if available in extract_response
            if extract_response:
                if hasattr(extract_response, 'linkedin_url') and extract_response.linkedin_url:
                    data_extract["linkedin_url"] = extract_response.linkedin_url
                if hasattr(extract_response, 'github_url') and extract_response.github_url:
                    data_extract["github_url"] = extract_response.github_url
                if hasattr(extract_response, 'codechef_url') and extract_response.codechef_url:
                    data_extract["codechef_url"] = extract_response.codechef_url
            
            # Remove duplicates from lists
            data_extract["skills"] = list(set(data_extract["skills"]))
            data_extract["certifications"] = list(set(data_extract["certifications"]))
            
            # Store in DataExtracts collection
            await self.db.DataExtracts.update_one(
                {"user_id": user_id},
                {"$set": data_extract},
                upsert=True
            )
            
            print(f"✅ Data stored in DataExtracts collection for user {user_id}")
            print(f"   Skills: {len(data_extract['skills'])}")
            print(f"   Projects: {len(data_extract['projects'])}")
            print(f"   Experience: {len(data_extract['experience'])}")
            print(f"   Education: {len(data_extract['education'])}")
            print(f"   Certifications: {len(data_extract['certifications'])}")
            
            # Create and store vector embedding
            await self._create_user_vector(user_id, extract_response, resume_data)

            return True
        except Exception as e:
            print(f"Error storing extracted data: {e}")
            return False

    async def _store_user_skills(self, skills: UserSkills) -> bool:
        """Store user skills data"""
        try:
            skills_data = skills.model_dump()
            skills_data["created_at"] = datetime.utcnow()
            skills_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_skills.update_one(
                {"user_id": skills.user_id},
                {"$set": skills_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error storing user skills: {e}")
            return False

    async def _store_user_projects(self, projects: UserProjects) -> bool:
        """Store user projects data"""
        try:
            projects_data = projects.model_dump()
            projects_data["created_at"] = datetime.utcnow()
            projects_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_projects.update_one(
                {"user_id": projects.user_id},
                {"$set": projects_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error storing user projects: {e}")
            return False

    async def _store_user_experience(self, experience: UserExperience) -> bool:
        """Store user experience data"""
        try:
            experience_data = experience.model_dump()
            experience_data["created_at"] = datetime.utcnow()
            experience_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_experience.update_one(
                {"user_id": experience.user_id},
                {"$set": experience_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error storing user experience: {e}")
            return False

    async def _store_user_codechef(self, codechef: UserCodeChefProfile) -> bool:
        """Store user CodeChef data"""
        try:
            codechef_data = codechef.model_dump()
            codechef_data["created_at"] = datetime.utcnow()
            codechef_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_codechef.update_one(
                {"user_id": codechef.user_id},
                {"$set": codechef_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error storing user CodeChef data: {e}")
            return False

    async def _store_user_resume(self, resume: UserResumeData) -> bool:
        """Store user resume data"""
        try:
            resume_data = resume.model_dump()
            resume_data["created_at"] = datetime.utcnow()
            resume_data["updated_at"] = datetime.utcnow()
            
            await self.db.user_resume_data.update_one(
                {"user_id": resume.user_id},
                {"$set": resume_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error storing user resume data: {e}")
            return False

    async def _create_user_vector(self, user_id: str, extract_response: Any, 
                                resume_data: Optional[Any] = None) -> bool:
        """Create vector embedding for user data and store in Pinecone"""
        try:
            if not self.pinecone_index:
                print("Pinecone not configured, skipping vector creation")
                return False

            # Get user profile for username and email
            user_profile = await self.get_user_profile(user_id)
            
            # Create comprehensive text representation of user data
            text_parts = []
            
            # Add username and email
            if user_profile:
                text_parts.append(f"Username: {user_profile.username or ''}")
                text_parts.append(f"Email: {user_profile.email or ''}")
                text_parts.append(f"Name: {user_profile.first_name or ''} {user_profile.last_name or ''}")
            
            # Add skills from multiple sources
            skills_list = []
            if extract_response and hasattr(extract_response, 'skills') and extract_response.skills:
                skills_list.extend(extract_response.skills.skills or [])
                text_parts.append(f"Skills: {', '.join(extract_response.skills.skills or [])}")
                text_parts.append(f"Languages: {', '.join(extract_response.skills.top_languages or [])}")

            # Add projects
            projects_list = []
            if extract_response and hasattr(extract_response, 'github') and extract_response.github:
                for repo in extract_response.github.github_repos:
                    project_info = f"{repo.name}: {repo.description or ''}"
                    projects_list.append(project_info)
                    text_parts.append(f"Project: {project_info}")
                    if repo.language:
                        text_parts.append(f"Language: {repo.language}")

            # Add certifications
            certifications_list = []
            if extract_response and hasattr(extract_response, 'linkedin') and extract_response.linkedin:
                if extract_response.linkedin.certifications:
                    certifications_list.extend(extract_response.linkedin.certifications)
                    text_parts.append(f"Certifications: {', '.join(extract_response.linkedin.certifications)}")
                if extract_response.linkedin.bio:
                    text_parts.append(f"Bio: {extract_response.linkedin.bio}")

            # Add CodeChef achievements
            if extract_response and hasattr(extract_response, 'codechef') and extract_response.codechef:
                text_parts.append(f"CodeChef Rating: {extract_response.codechef.rating}")
                text_parts.append(f"CodeChef Stars: {extract_response.codechef.stars}")
                if extract_response.codechef.certificates:
                    certifications_list.extend(extract_response.codechef.certificates)
                    text_parts.append(f"CodeChef Certificates: {', '.join(extract_response.codechef.certificates)}")

            # Add resume data
            experience_list = []
            education_list = []
            if resume_data:
                if hasattr(resume_data, 'skills') and resume_data.skills:
                    skills_list.extend(resume_data.skills)
                    text_parts.append(f"Resume Skills: {', '.join(resume_data.skills)}")
                if hasattr(resume_data, 'experience') and resume_data.experience:
                    for exp in resume_data.experience:
                        exp_info = f"{exp.get('title', '')} at {exp.get('company', '')}"
                        experience_list.append(exp_info)
                        text_parts.append(f"Experience: {exp_info}")
                if hasattr(resume_data, 'education') and resume_data.education:
                    for edu in resume_data.education:
                        edu_info = f"{edu.get('degree', '')} from {edu.get('institution', '')}"
                        education_list.append(edu_info)
                        text_parts.append(f"Education: {edu_info}")
                if hasattr(resume_data, 'certifications') and resume_data.certifications:
                    for cert in resume_data.certifications:
                        cert_info = cert.get('name', '') if isinstance(cert, dict) else str(cert)
                        certifications_list.append(cert_info)
                        text_parts.append(f"Resume Certification: {cert_info}")

            # Combine all text
            combined_text = " ".join(text_parts)
            
            if not combined_text.strip():
                print("No text data to create vector from")
                return False

            # Generate embedding (using a simple placeholder for now)
            # In a real implementation, you would use OpenAI's embedding API
            import numpy as np
            embedding = np.random.rand(1536).tolist()  # Placeholder embedding

            # Store in Pinecone with comprehensive metadata
            vector_id = f"user_{user_id}"
            metadata = {
                "user_id": user_id,
                "username": user_profile.username if user_profile else "",
                "useremail": user_profile.email if user_profile else "",
                "skills": skills_list,
                "projects": projects_list,
                "certifications": certifications_list,
                "experience": experience_list,
                "education": education_list,
                "text_length": len(combined_text),
                "data_sources": ["profile", "resume"] if resume_data else ["profile"],
                "total_skills": len(skills_list),
                "total_projects": len(projects_list),
                "total_certifications": len(certifications_list),
                "total_experience": len(experience_list),
                "total_education": len(education_list)
            }

            self.pinecone_index.upsert(
                vectors=[(vector_id, embedding, metadata)]
            )

            # Store vector reference in MongoDB
            vector_data = UserVector(
                user_id=user_id,
                vector_id=vector_id,
                vector_data={"values": embedding},
                metadata=metadata
            )
            
            vector_doc = vector_data.model_dump()
            vector_doc["created_at"] = datetime.utcnow()
            
            await self.db.user_vectors.update_one(
                {"user_id": user_id},
                {"$set": vector_doc},
                upsert=True
            )

            print(f"✅ Vector created and stored for user {user_id} with {len(skills_list)} skills, {len(projects_list)} projects, {len(certifications_list)} certifications")
            return True
        except Exception as e:
            print(f"Error creating user vector: {e}")
            return False

    async def get_user_skills(self, user_id: str) -> Optional[UserSkills]:
        """Get user skills by user_id"""
        try:
            doc = await self.db.user_skills.find_one({"user_id": user_id})
            if doc:
                return UserSkills(**doc)
            return None
        except Exception as e:
            print(f"Error getting user skills: {e}")
            return None

    async def get_user_projects(self, user_id: str) -> Optional[UserProjects]:
        """Get user projects by user_id"""
        try:
            doc = await self.db.user_projects.find_one({"user_id": user_id})
            if doc:
                return UserProjects(**doc)
            return None
        except Exception as e:
            print(f"Error getting user projects: {e}")
            return None

    async def get_user_experience(self, user_id: str) -> Optional[UserExperience]:
        """Get user experience by user_id"""
        try:
            doc = await self.db.user_experience.find_one({"user_id": user_id})
            if doc:
                return UserExperience(**doc)
            return None
        except Exception as e:
            print(f"Error getting user experience: {e}")
            return None

    async def get_codechef_profile(self, user_id: str) -> Optional[UserCodeChefProfile]:
        """Get user CodeChef profile by user_id"""
        try:
            doc = await self.db.user_codechef.find_one({"user_id": user_id})
            if doc:
                return UserCodeChefProfile(**doc)
            return None
        except Exception as e:
            print(f"Error getting user CodeChef profile: {e}")
            return None

    async def get_resume_data(self, user_id: str) -> Optional[UserResumeData]:
        """Get user resume data by user_id"""
        try:
            doc = await self.db.user_resume_data.find_one({"user_id": user_id})
            if doc:
                return UserResumeData(**doc)
            return None
        except Exception as e:
            print(f"Error getting user resume data: {e}")
            return None

    async def get_user_vector(self, user_id: str) -> Optional[UserVector]:
        """Get user vector by user_id"""
        try:
            doc = await self.db.user_vectors.find_one({"user_id": user_id})
            if doc:
                return UserVector(**doc)
            return None
        except Exception as e:
            print(f"Error getting user vector: {e}")
            return None

    async def update_user_summary(self, summary: UserDataSummary) -> bool:
        """Update user summary"""
        try:
            summary_data = summary.model_dump()
            summary_data["last_updated"] = datetime.utcnow()
            
            await self.db.user_summaries.update_one(
                {"user_id": summary.user_id},
                {"$set": summary_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error updating user summary: {e}")
            return False

    async def get_user_data_extract(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user data from DataExtracts collection"""
        try:
            doc = await self.db.DataExtracts.find_one({"user_id": user_id})
            if doc:
                # Convert ObjectId to string for JSON serialization
                doc["_id"] = str(doc["_id"])
                return doc
            return None
        except Exception as e:
            print(f"Error getting user data extract: {e}")
            return None

    async def search_similar_users(self, user_id: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar users using vector similarity"""
        try:
            if not self.pinecone_index:
                print("Pinecone not configured, cannot search similar users")
                return []

            # Get user's vector
            user_vector = await self.get_user_vector(user_id)
            if not user_vector:
                print(f"No vector found for user {user_id}")
                return []

            # Search in Pinecone
            query_results = self.pinecone_index.query(
                vector=user_vector.vector_data["values"],
                top_k=top_k + 1,  # +1 to exclude self
                include_metadata=True
            )

            similar_users = []
            for match in query_results.matches:
                if match.id != f"user_{user_id}":  # Exclude self
                    similar_users.append({
                        "user_id": match.metadata.get("user_id"),
                        "similarity_score": match.score,
                        "metadata": match.metadata
                    })

            return similar_users
        except Exception as e:
            print(f"Error searching similar users: {e}")
            return []


# Initialize the repository
user_data_repo = UserDataRepository()
