from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid
import json
from pinecone import Pinecone
from motor.motor_asyncio import AsyncIOMotorDatabase

from ..config.settings import get_settings
from .connection import get_database


class ChatRepository:
    def __init__(self):
        self.settings = get_settings()
        self.db = get_database()
        
        # Initialize Pinecone
        if self.settings.pinecone_api_key:
            try:
                self.pinecone_client = Pinecone(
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

    async def save_chat_message(self, user_email: str, message: str, response: str, 
                               context: str = "job_search_career", metadata: Optional[Dict] = None) -> bool:
        """Save a chat message and response to Pinecone with user email"""
        try:
            if not self.pinecone_index:
                print("Pinecone index not available, falling back to MongoDB")
                return await self._save_to_mongodb(user_email, message, response, context, metadata)
            
            # Create a unique ID for the chat message
            chat_id = str(uuid.uuid4())
            
            # Prepare the text for embedding (combine user message and AI response)
            text_for_embedding = f"User: {message}\nAI: {response}"
            
            # For now, we'll use a simple hash as embedding (in production, use a proper embedding model)
            # This is a placeholder - you should replace this with actual embeddings
            import hashlib
            embedding_hash = hashlib.md5(text_for_embedding.encode()).hexdigest()
            # Convert hash to 1024-dimensional vector (simple approach)
            embedding = [float(int(embedding_hash[i:i+2], 16)) / 255.0 for i in range(0, len(embedding_hash), 2)]
            # Pad or truncate to 1024 dimensions
            while len(embedding) < 1024:
                embedding.extend(embedding[:min(1024 - len(embedding), len(embedding))])
            embedding = embedding[:1024]
            
            # Prepare metadata
            chat_metadata = {
                "user_email": user_email,
                "message": message,
                "response": response,
                "context": context,
                "timestamp": datetime.utcnow().isoformat(),
                "chat_id": chat_id,
                "type": "chat_message"
            }
            
            if metadata:
                chat_metadata.update(metadata)
            
            # Upsert to Pinecone
            self.pinecone_index.upsert(
                vectors=[{
                    "id": chat_id,
                    "values": embedding,
                    "metadata": chat_metadata
                }]
            )
            
            # Also save to MongoDB as backup
            await self._save_to_mongodb(user_email, message, response, context, metadata, chat_id)
            
            return True
            
        except Exception as e:
            print(f"Error saving chat message to Pinecone: {e}")
            # Fallback to MongoDB
            return await self._save_to_mongodb(user_email, message, response, context, metadata)

    async def get_user_chats(self, user_email: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieve chat messages for a specific user from Pinecone"""
        try:
            if not self.pinecone_index:
                print("Pinecone index not available, falling back to MongoDB")
                return await self._get_from_mongodb(user_email, limit)
            
            # Query Pinecone for user's chat messages
            results = self.pinecone_index.query(
                vector=[0] * 1024,  # Placeholder vector
                filter={"user_email": {"$eq": user_email}, "type": {"$eq": "chat_message"}},
                top_k=limit,
                include_metadata=True
            )
            
            chats = []
            for match in results.matches:
                chats.append({
                    "id": match.id,
                    "message": match.metadata.get("message", ""),
                    "response": match.metadata.get("response", ""),
                    "context": match.metadata.get("context", "job_search_career"),
                    "timestamp": match.metadata.get("timestamp", ""),
                    "score": match.score
                })
            
            # Sort by timestamp (newest first)
            chats.sort(key=lambda x: x["timestamp"], reverse=True)
            
            return chats
            
        except Exception as e:
            print(f"Error retrieving chats from Pinecone: {e}")
            # Fallback to MongoDB
            return await self._get_from_mongodb(user_email, limit)

    async def search_user_chats(self, user_email: str, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search through user's chat messages"""
        try:
            if not self.pinecone_index:
                print("Pinecone index not available, falling back to MongoDB")
                return await self._search_from_mongodb(user_email, query, limit)
            
            # Create embedding for search query (placeholder)
            import hashlib
            query_hash = hashlib.md5(query.encode()).hexdigest()
            query_embedding = [float(int(query_hash[i:i+2], 16)) / 255.0 for i in range(0, len(query_hash), 2)]
            while len(query_embedding) < 1024:
                query_embedding.extend(query_embedding[:min(1024 - len(query_embedding), len(query_embedding))])
            query_embedding = query_embedding[:1024]
            
            # Search in Pinecone
            results = self.pinecone_index.query(
                vector=query_embedding,
                filter={"user_email": {"$eq": user_email}, "type": {"$eq": "chat_message"}},
                top_k=limit,
                include_metadata=True
            )
            
            chats = []
            for match in results.matches:
                chats.append({
                    "id": match.id,
                    "message": match.metadata.get("message", ""),
                    "response": match.metadata.get("response", ""),
                    "context": match.metadata.get("context", "job_search_career"),
                    "timestamp": match.metadata.get("timestamp", ""),
                    "score": match.score
                })
            
            return chats
            
        except Exception as e:
            print(f"Error searching chats in Pinecone: {e}")
            # Fallback to MongoDB
            return await self._search_from_mongodb(user_email, query, limit)

    async def _save_to_mongodb(self, user_email: str, message: str, response: str, 
                              context: str, metadata: Optional[Dict], chat_id: Optional[str] = None) -> bool:
        """Save chat message to MongoDB as backup"""
        try:
            chat_doc = {
                "chat_id": chat_id or str(uuid.uuid4()),
                "user_email": user_email,
                "message": message,
                "response": response,
                "context": context,
                "timestamp": datetime.utcnow(),
                "metadata": metadata or {}
            }
            
            await self.db.chat_messages.insert_one(chat_doc)
            return True
            
        except Exception as e:
            print(f"Error saving to MongoDB: {e}")
            return False

    async def _get_from_mongodb(self, user_email: str, limit: int) -> List[Dict[str, Any]]:
        """Retrieve chat messages from MongoDB"""
        try:
            cursor = self.db.chat_messages.find(
                {"user_email": user_email}
            ).sort("timestamp", -1).limit(limit)
            
            chats = []
            async for doc in cursor:
                chats.append({
                    "id": doc["chat_id"],
                    "message": doc["message"],
                    "response": doc["response"],
                    "context": doc["context"],
                    "timestamp": doc["timestamp"].isoformat(),
                    "score": 1.0  # Default score for MongoDB results
                })
            
            return chats
            
        except Exception as e:
            print(f"Error retrieving from MongoDB: {e}")
            return []

    async def _search_from_mongodb(self, user_email: str, query: str, limit: int) -> List[Dict[str, Any]]:
        """Search chat messages in MongoDB"""
        try:
            # Simple text search in MongoDB
            cursor = self.db.chat_messages.find({
                "user_email": user_email,
                "$or": [
                    {"message": {"$regex": query, "$options": "i"}},
                    {"response": {"$regex": query, "$options": "i"}}
                ]
            }).sort("timestamp", -1).limit(limit)
            
            chats = []
            async for doc in cursor:
                chats.append({
                    "id": doc["chat_id"],
                    "message": doc["message"],
                    "response": doc["response"],
                    "context": doc["context"],
                    "timestamp": doc["timestamp"].isoformat(),
                    "score": 1.0  # Default score for MongoDB results
                })
            
            return chats
            
        except Exception as e:
            print(f"Error searching in MongoDB: {e}")
            return []

    async def save_resume_data(self, user_email: str, resume_data: Dict[str, Any]) -> bool:
        """Save resume data (skills, education, certifications, projects, email, phone) to Pinecone"""
        try:
            if not self.pinecone_index:
                print("Pinecone index not available, falling back to MongoDB")
                return await self._save_resume_to_mongodb(user_email, resume_data)
            
            # Create a unique ID for the resume data
            resume_id = str(uuid.uuid4())
            
            # Extract key resume information
            skills = resume_data.get('skills', [])
            education = resume_data.get('education', [])
            certifications = resume_data.get('certifications', [])
            projects = resume_data.get('projects', [])
            email = resume_data.get('email', '')
            phone = resume_data.get('phone', '')
            name = resume_data.get('name', '')
            
            # Prepare the text for embedding (combine all resume data)
            text_for_embedding = f"""
            Name: {name}
            Email: {email}
            Phone: {phone}
            Skills: {', '.join(skills) if isinstance(skills, list) else skills}
            Education: {', '.join([str(edu) for edu in education]) if isinstance(education, list) else education}
            Certifications: {', '.join([str(cert) for cert in certifications]) if isinstance(certifications, list) else certifications}
            Projects: {', '.join([str(proj) for proj in projects]) if isinstance(projects, list) else projects}
            """
            
            # Create embedding (same approach as chat messages)
            import hashlib
            embedding_hash = hashlib.md5(text_for_embedding.encode()).hexdigest()
            embedding = [float(int(embedding_hash[i:i+2], 16)) / 255.0 for i in range(0, len(embedding_hash), 2)]
            while len(embedding) < 1024:
                embedding.extend(embedding[:min(1024 - len(embedding), len(embedding))])
            embedding = embedding[:1024]
            
            # Prepare metadata - only store simple fields for Pinecone
            resume_metadata = {
                "user_email": user_email,
                "type": "resume_data",
                "timestamp": datetime.utcnow().isoformat(),
                "resume_id": resume_id,
                "message": f"Resume data for {name}",
                "response": "Resume data stored",
                "context": "resume_storage",
                "name": name,
                "email": email,
                "phone": phone,
                "skills_count": len(skills) if isinstance(skills, list) else 0,
                "education_count": len(education) if isinstance(education, list) else 0,
                "certifications_count": len(certifications) if isinstance(certifications, list) else 0,
                "projects_count": len(projects) if isinstance(projects, list) else 0
                # Note: Full resume_data is stored in MongoDB, not in Pinecone metadata
            }
            
            # Upsert to Pinecone
            self.pinecone_index.upsert(
                vectors=[{
                    "id": resume_id,
                    "values": embedding,
                    "metadata": resume_metadata
                }]
            )
            
            # Also save to MongoDB as backup
            await self._save_resume_to_mongodb(user_email, resume_data, resume_id)
            
            print(f"Successfully saved resume data to Pinecone for user {user_email}")
            return True
            
        except Exception as e:
            print(f"Error saving resume data to Pinecone: {e}")
            # Fallback to MongoDB
            return await self._save_resume_to_mongodb(user_email, resume_data)

    async def get_user_resume_data(self, user_email: str) -> Optional[Dict[str, Any]]:
        """Retrieve resume data for a specific user from MongoDB (Pinecone stores metadata only)"""
        try:
            # Use MongoDB as primary source since Pinecone can't store complex resume data
            print("Retrieving resume data from MongoDB")
            return await self._get_resume_from_mongodb(user_email)
            
            # Query Pinecone for resume data - use same approach as chat messages
            print(f"Querying Pinecone for resume data for user: {user_email}")
            query_response = self.pinecone_index.query(
                vector=[0] * 1024,  # Dummy vector for query
                filter={"user_email": {"$eq": user_email}},
                include_metadata=True,
                top_k=10
            )
            
            print(f"Pinecone query response: {len(query_response.matches)} matches found")
            for i, match in enumerate(query_response.matches):
                print(f"Match {i}: type={match.metadata.get('type')}, timestamp={match.metadata.get('timestamp')}")
            
            # Find resume data entries
            resume_matches = [match for match in query_response.matches 
                            if match.metadata.get('type') == 'resume_data']
            
            print(f"Resume data matches: {len(resume_matches)}")
            
            if resume_matches:
                # Return the most recent resume data
                latest_resume = max(resume_matches, key=lambda x: x.metadata.get('timestamp', ''))
                return latest_resume.metadata.get('resume_data')
            
            return None
            
        except Exception as e:
            print(f"Error retrieving resume data from Pinecone: {e}")
            # Fallback to MongoDB
            return await self._get_resume_from_mongodb(user_email)

    async def _save_resume_to_mongodb(self, user_email: str, resume_data: Dict[str, Any], resume_id: str = None) -> bool:
        """Save resume data to MongoDB as backup"""
        try:
            if not resume_id:
                resume_id = str(uuid.uuid4())
            
            resume_doc = {
                "resume_id": resume_id,
                "user_email": user_email,
                "resume_data": resume_data,
                "timestamp": datetime.utcnow()
            }
            
            print(f"Saving resume to MongoDB: {resume_doc}")
            result = await self.db.resume_data.insert_one(resume_doc)
            print(f"MongoDB insert result: {result.inserted_id}")
            return True
            
        except Exception as e:
            print(f"Error saving resume to MongoDB: {e}")
            return False

    async def _get_resume_from_mongodb(self, user_email: str) -> Optional[Dict[str, Any]]:
        """Retrieve resume data from MongoDB"""
        try:
            print(f"Querying MongoDB for user: {user_email}")
            doc = await self.db.resume_data.find_one(
                {"user_email": user_email},
                sort=[("timestamp", -1)]
            )
            
            print(f"MongoDB query result: {doc}")
            
            if doc:
                return doc.get("resume_data")
            
            return None
            
        except Exception as e:
            print(f"Error retrieving resume from MongoDB: {e}")
            return None

    async def delete_user_chats(self, user_email: str) -> bool:
        """Delete all chat messages and resume data for a user"""
        try:
            # Delete from MongoDB
            await self.db.chat_messages.delete_many({"user_email": user_email})
            await self.db.resume_data.delete_many({"user_email": user_email})
            
            # Delete from Pinecone (if available)
            if self.pinecone_index:
                try:
                    # Note: Pinecone doesn't support bulk delete by metadata filter
                    # You would need to query first, then delete by IDs
                    results = self.pinecone_index.query(
                        vector=[0] * 1024,
                        filter={"user_email": {"$eq": user_email}},
                        top_k=10000,  # Large number to get all
                        include_metadata=False
                    )
                    
                    if results.matches:
                        ids_to_delete = [match.id for match in results.matches]
                        self.pinecone_index.delete(ids=ids_to_delete)
                        
                except Exception as e:
                    print(f"Error deleting from Pinecone: {e}")
            
            return True
            
        except Exception as e:
            print(f"Error deleting user chats: {e}")
            return False
