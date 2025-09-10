from typing import Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Depends, Header

from ..services.user_service import user_service
from ..core.models.schemas import (
    ExtractRequest, ExtractResponse, ResumeRequest, ResumeExtract,
    UserDataSummary
)

router = APIRouter(prefix="/user", tags=["User Data Management"])


async def get_current_user(user_email: str = Header(..., alias="X-User-Email")) -> Dict[str, Any]:
    """Get current user from email header"""
    try:
        if not user_email:
            raise HTTPException(status_code=400, detail="User email is required")
        
        user_data = await user_service.get_user_from_email(user_email)
        
        if not user_data:
            raise HTTPException(status_code=400, detail="Invalid user email")
        
        return user_data
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"User identification failed: {str(e)}")


@router.post("/extract-and-store")
async def extract_and_store_user_data(
    request: ExtractRequest,
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Extract profile data and store it for the authenticated user"""
    try:
        from ..services.extract_service import extract_service
        
        # Extract data from profiles
        extract_response = await extract_service.extract_profiles(
            linkedin_url=request.linkedin_url,
            github_url=request.github_url,
            codechef_url=request.codechef_url
        )
        
        # Store extracted data for the user
        success = await user_service.store_user_extracted_data(
            user_id=current_user["user_id"],
            extract_response=extract_response
        )
        
        if success:
            # Create or update user profile
            await user_service.create_or_update_user_profile(current_user)
            
            return {
                "success": True,
                "message": "Profile data extracted and stored successfully",
                "data": extract_response.dict(),
                "user_id": current_user["user_id"]
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to store user data")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error extracting and storing data: {str(e)}")


@router.post("/store-resume")
async def store_user_resume(
    request: ResumeRequest,
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Store resume data for the authenticated user"""
    try:
        from ..services.resume_service import resume_service
        
        # Extract resume data
        resume_data = await resume_service.extract_resume_data(
            resume_file=request.resume_file,
            file_type=request.file_type,
            candidate_name=request.candidate_name,
            email=request.email
        )
        
        # Store resume data for the user
        success = await user_service.store_user_extracted_data(
            user_id=current_user["user_id"],
            extract_response=None,  # No profile extraction
            resume_data=resume_data
        )
        
        if success:
            return {
                "success": True,
                "message": "Resume data stored successfully",
                "data": resume_data.dict(),
                "user_id": current_user["user_id"]
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to store resume data")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error storing resume data: {str(e)}")


@router.get("/profile")
async def get_user_profile(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user profile data"""
    try:
        profile = await user_service.get_user_data_summary(current_user["user_id"])
        
        if profile:
            return {
                "success": True,
                "data": profile.dict(),
                "user_id": current_user["user_id"]
            }
        else:
            return {
                "success": True,
                "data": None,
                "message": "No profile data found",
                "user_id": current_user["user_id"]
            }
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user profile: {str(e)}")


@router.get("/skills")
async def get_user_skills(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user skills summary"""
    try:
        skills = await user_service.get_user_skills_summary(current_user["user_id"])
        
        return {
            "success": True,
            "data": skills,
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user skills: {str(e)}")


@router.get("/projects")
async def get_user_projects(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user projects summary"""
    try:
        projects = await user_service.get_user_projects_summary(current_user["user_id"])
        
        return {
            "success": True,
            "data": projects,
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user projects: {str(e)}")


@router.get("/codechef")
async def get_user_codechef(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user CodeChef summary"""
    try:
        codechef = await user_service.get_user_codechef_summary(current_user["user_id"])
        
        return {
            "success": True,
            "data": codechef,
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user CodeChef data: {str(e)}")


@router.get("/resume")
async def get_user_resume(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user resume summary"""
    try:
        resume = await user_service.get_user_resume_summary(current_user["user_id"])
        
        return {
            "success": True,
            "data": resume,
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user resume data: {str(e)}")


@router.get("/summary")
async def get_user_summary(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get complete user data summary"""
    try:
        summary = await user_service.get_user_data_summary(current_user["user_id"])
        
        if summary:
            return {
                "success": True,
                "data": summary.dict(),
                "user_id": current_user["user_id"]
            }
        else:
            return {
                "success": True,
                "data": None,
                "message": "No user data found",
                "user_id": current_user["user_id"]
            }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user summary: {str(e)}")


@router.get("/similar-users")
async def get_similar_users(
    current_user: Dict[str, Any] = Depends(get_current_user),
    top_k: int = 5
) -> Dict[str, Any]:
    """Get similar users using vector similarity search"""
    try:
        from ..core.database.user_data_repository import user_data_repo
        
        similar_users = await user_data_repo.search_similar_users(
            user_id=current_user["user_id"],
            top_k=top_k
        )
        
        return {
            "success": True,
            "data": {
                "similar_users": similar_users,
                "total_found": len(similar_users),
                "search_parameters": {
                    "user_id": current_user["user_id"],
                    "top_k": top_k
                }
            },
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error finding similar users: {str(e)}")


@router.post("/create-pinecone-index")
async def create_pinecone_index() -> Dict[str, Any]:
    """Create Pinecone index for career mentor vectors"""
    try:
        from ..core.config.settings import get_settings
        import pinecone
        
        settings = get_settings()
        
        if not settings.pinecone_api_key:
            raise HTTPException(status_code=400, detail="Pinecone API key not configured")
        
        # Initialize Pinecone client
        pc = pinecone.Pinecone(api_key=settings.pinecone_api_key)
        
        # Check if index already exists
        if settings.pinecone_index_name in pc.list_indexes().names():
            return {
                "success": True,
                "message": f"Index '{settings.pinecone_index_name}' already exists",
                "index_name": settings.pinecone_index_name
            }
        
        # Create the index
        pc.create_index(
            name=settings.pinecone_index_name,
            dimension=1536,
            metric="cosine",
            spec=pinecone.ServerlessSpec(
                cloud="aws",
                region="us-west-2"
            )
        )
        
        return {
            "success": True,
            "message": f"Index '{settings.pinecone_index_name}' created successfully",
            "index_name": settings.pinecone_index_name,
            "dimension": 1536,
            "metric": "cosine"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating Pinecone index: {str(e)}")


@router.get("/pinecone-status")
async def get_pinecone_status() -> Dict[str, Any]:
    """Get Pinecone index status and statistics"""
    try:
        from ..core.database.user_data_repository import user_data_repo
        
        if not user_data_repo.pinecone_index:
            return {
                "success": False,
                "message": "Pinecone not configured or index not found",
                "index_status": "not_available"
            }
        
        # Get index stats
        index_stats = user_data_repo.pinecone_index.describe_index_stats()
        
        return {
            "success": True,
            "message": "Pinecone index is available",
            "index_name": user_data_repo.settings.pinecone_index_name,
            "total_vectors": index_stats.total_vector_count,
            "dimension": index_stats.dimension,
            "metric": index_stats.metric,
            "index_status": "active"
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error getting Pinecone status: {str(e)}",
            "index_status": "error"
        }


@router.get("/data-extract")
async def get_user_data_extract(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Get user data from DataExtracts collection"""
    try:
        from ..core.database.user_data_repository import user_data_repo
        
        data_extract = await user_data_repo.get_user_data_extract(current_user["user_id"])
        
        if data_extract:
            return {
                "success": True,
                "data": data_extract,
                "user_id": current_user["user_id"]
            }
        else:
            return {
                "success": True,
                "data": None,
                "message": "No data found in DataExtracts collection",
                "user_id": current_user["user_id"]
            }
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting user data extract: {str(e)}")


@router.delete("/data")
async def delete_user_data(
    current_user: Dict[str, Any] = Depends(get_current_user)
) -> Dict[str, Any]:
    """Delete all user data"""
    try:
        from ..core.database.repositories import user_data_repo
        
        # Delete all user data
        await user_data_repo.profiles.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.skills.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.projects.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.experience.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.codechef.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.resume_data.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.vectors.delete_one({"user_id": current_user["user_id"]})
        await user_data_repo.summaries.delete_one({"user_id": current_user["user_id"]})
        
        return {
            "success": True,
            "message": "All user data deleted successfully",
            "user_id": current_user["user_id"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting user data: {str(e)}")
