from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field, field_validator

from ..utils.validators import (
    parse_github_username_from_url,
    parse_linkedin_url,
    parse_codechef_handle_from_url,
)


class ExtractRequest(BaseModel):
    linkedin_url: Optional[str] = Field(default=None)
    github_url: Optional[str] = Field(default=None)
    codechef_url: Optional[str] = Field(default=None)

    @field_validator("linkedin_url", mode="before")
    @classmethod
    def _validate_linkedin(cls, v: Any) -> Any:
        if v in (None, ""):
            return None
        return parse_linkedin_url(str(v))

    @field_validator("github_url", mode="before")
    @classmethod
    def _validate_github(cls, v: Any) -> Any:
        if v in (None, ""):
            return None
        username = parse_github_username_from_url(str(v))
        return f"https://github.com/{username}" if username else None

    @field_validator("codechef_url", mode="before")
    @classmethod
    def _validate_codechef(cls, v: Any) -> Any:
        if v in (None, ""):
            return None
        handle = parse_codechef_handle_from_url(str(v))
        return f"https://www.codechef.com/users/{handle}" if handle else None


class GitHubRepo(BaseModel):
    name: str
    description: Optional[str] = None
    html_url: str
    live_link: Optional[str] = None
    stargazers_count: int = 0
    forks_count: int = 0
    language: Optional[str] = None
    topics: List[str] = []


class LinkedInProfile(BaseModel):
    full_name: Optional[str] = None
    headline: Optional[str] = None
    bio: Optional[str] = None
    certifications: List[Dict] = []
    achievements: List[Dict] = []


class CodeChefStats(BaseModel):
    handle: str
    rating: Optional[int] = None
    stars: Optional[str] = None
    highest_rating: Optional[int] = None
    global_rank: Optional[int] = None
    country_rank: Optional[int] = None
    solved_count: Optional[int] = None
    certificates: List[str] = []


class ExtractResponse(BaseModel):
    linkedin: Optional[LinkedInProfile] = None
    github_repos: List[GitHubRepo] = []
    codechef: Optional[CodeChefStats] = None
    message: Optional[str] = None
    database_status: Optional[str] = None


class ResumeExtract(BaseModel):
    candidate_name: Optional[str] = None
    email: Optional[str] = None
    file_type: str
    extracted_at: str
    skills: List[str] = []
    experience: List[Dict] = []
    education: List[Dict] = []
    certifications: List[Dict] = []
    languages: List[str] = []
    projects: List[Dict] = []
    achievements: List[Dict] = []


class ResumeRequest(BaseModel):
    resume_file: str  # Base64 encoded file
    file_type: str
    candidate_name: Optional[str] = None
    email: Optional[str] = None


class ResumeLinkRequest(BaseModel):
    drive_url: str
    candidate_name: Optional[str] = None
    email: Optional[str] = None


class ResumeResponse(BaseModel):
    resume_data: ResumeExtract
    message: str
    database_status: Optional[str] = None


class UserUpsertRequest(BaseModel):
    user_data: Dict[str, Any]


# User Data Management Models
class UserProfile(BaseModel):
    user_id: str
    email: str
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserSkills(BaseModel):
    user_id: str
    skills: List[str] = []
    top_languages: List[str] = []
    skill_levels: Optional[Dict[str, str]] = None
    extracted_from: List[str] = []
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserProjects(BaseModel):
    user_id: str
    github_repos: List[GitHubRepo] = []
    total_repositories: int = 0
    total_stars: int = 0
    total_forks: int = 0
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserExperience(BaseModel):
    user_id: str
    linkedin_experience: List[Dict[str, Any]] = []
    total_years_experience: float = 0.0
    current_position: Optional[str] = None
    current_company: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserCodeChefProfile(BaseModel):
    user_id: str
    handle: str
    rating: Optional[int] = None
    stars: Optional[str] = None
    highest_rating: Optional[int] = None
    global_rank: Optional[int] = None
    country_rank: Optional[int] = None
    solved_count: Optional[int] = None
    certificates: List[str] = []
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserResumeData(BaseModel):
    user_id: str
    resume_extract: Any  # ResumeExtract or Dict
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class UserVector(BaseModel):
    user_id: str
    vector_id: str
    vector_data: Dict[str, Any]
    metadata: Dict[str, Any]
    created_at: Optional[str] = None


class UserDataSummary(BaseModel):
    user_id: str
    profile: Optional[UserProfile] = None
    skills: Optional[UserSkills] = None
    projects: Optional[UserProjects] = None
    experience: Optional[UserExperience] = None
    codechef: Optional[UserCodeChefProfile] = None
    resume: Optional[UserResumeData] = None
    vector_id: Optional[str] = None
    last_updated: Optional[str] = None
