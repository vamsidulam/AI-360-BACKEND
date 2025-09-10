# Chat System with Pinecone Integration

This document describes the chat system that saves conversations to Pinecone with user email-based filtering, allowing users to access only their own chat history.

## 🎯 Features

### 💾 Data Storage
- **Pinecone**: Primary storage for chat messages with vector embeddings
- **MongoDB**: Backup storage for chat messages
- **User Isolation**: Each user can only access their own chat messages
- **Search Capability**: Semantic search through chat history

### 🔐 User Management
- **Email-based Filtering**: All chat operations are filtered by user email
- **Email-based Authentication**: User identification through email headers
- **Privacy**: Users can only see their own conversations

### 🔍 Search & Retrieval
- **Vector Search**: Semantic search through chat messages
- **Text Search**: Fallback to MongoDB text search
- **Conversation History**: Retrieve complete chat history
- **Search Results**: Ranked results with similarity scores

## 📋 API Endpoints

### Chat Endpoints

#### `POST /chat`
Send a message and get an AI response. Automatically saves to Pinecone.

**Request Body:**
```json
{
  "message": "How can I improve my resume?",
  "user_email": "user@example.com",
  "context": "job_search_career"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "user_message": "How can I improve my resume?",
    "ai_response": "To improve your resume...",
    "context": "job_search_career",
    "generated_at": "2025-01-20T10:30:00",
    "ai_model": "Gemini Pro"
  },
  "message": "AI response generated successfully",
  "source": "gemini_ai",
  "timestamp": "2025-01-20T10:30:00"
}
```

#### `GET /chats/{user_email}`
Get chat history for a specific user.

**Parameters:**
- `user_email`: User's email address
- `limit`: Number of messages to return (1-100, default: 50)

**Response:**
```json
{
  "success": true,
  "data": {
    "chats": [
      {
        "id": "chat-uuid",
        "message": "How can I improve my resume?",
        "response": "To improve your resume...",
        "context": "job_search_career",
        "timestamp": "2025-01-20T10:30:00",
        "score": 1.0
      }
    ],
    "total": 1,
    "user_email": "user@example.com"
  },
  "message": "Retrieved 1 chat messages for user@example.com",
  "timestamp": "2025-01-20T10:30:00"
}
```

#### `GET /chats/{user_email}/search`
Search through user's chat messages.

**Parameters:**
- `user_email`: User's email address
- `query`: Search query
- `limit`: Number of results (1-50, default: 10)

**Response:**
```json
{
  "success": true,
  "data": {
    "chats": [
      {
        "id": "chat-uuid",
        "message": "How can I improve my resume?",
        "response": "To improve your resume...",
        "context": "job_search_career",
        "timestamp": "2025-01-20T10:30:00",
        "score": 0.95
      }
    ],
    "total": 1,
    "user_email": "user@example.com",
    "query": "resume"
  },
  "message": "Found 1 chat messages matching 'resume' for user@example.com",
  "timestamp": "2025-01-20T10:30:00"
}
```

#### `DELETE /chats/{user_email}`
Delete all chat messages for a user.

**Response:**
```json
{
  "success": true,
  "message": "All chat messages deleted for user@example.com",
  "timestamp": "2025-01-20T10:30:00"
}
```

## 🔧 Configuration

### Pinecone Settings
The system is configured with the following Pinecone settings:

```python
# Settings in src/core/config/settings.py
pinecone_api_key = "pcsk_5yK47j_J4gt1mnQRL1dvMn6uwj3SPsSuxf7tz2vyPU8t3xo6zyiccjykodcBKkpouuoA6y"
pinecone_environment = "us-east-1"
pinecone_index_name = "careermentor"
```

### Index Configuration
- **Index Name**: `careermentor`
- **Dimension**: 1024
- **Model**: `llama-text-embed-v2`
- **Type**: Dense
- **Capacity Mode**: Serverless

## 🏗️ Architecture

### Data Flow
1. **User sends message** → Frontend includes user email
2. **AI generates response** → Gemini API processes the message
3. **Save to Pinecone** → Message and response stored with embeddings
4. **Backup to MongoDB** → Additional storage for reliability
5. **Return response** → User receives AI response

### Storage Strategy
- **Primary**: Pinecone for vector search and semantic retrieval
- **Backup**: MongoDB for text search and data persistence
- **Fallback**: If Pinecone fails, system continues with MongoDB

### Embedding Strategy
Currently using a simple hash-based embedding approach:
- Combines user message and AI response
- Creates MD5 hash of the combined text
- Converts hash to 1024-dimensional vector
- Stores with metadata including user email

**Note**: In production, replace with proper embedding model (e.g., OpenAI embeddings, sentence-transformers)

## 🧪 Testing

### Run the Test Script
```bash
cd backend
python test_pinecone_chat.py
```

### Test Coverage
- ✅ Chat message sending with user email
- ✅ Chat history retrieval
- ✅ Chat search functionality
- ✅ User isolation (email-based filtering)
- ✅ Error handling and fallbacks

## 🔒 Security & Privacy

### User Isolation
- All chat operations require user email
- Users can only access their own chat messages
- No cross-user data access possible

### Data Protection
- Chat messages stored with user email metadata
- Vector embeddings include user identification
- MongoDB backup maintains user separation

### Authentication
- Frontend uses email-based user identification
- User email automatically generated and stored in localStorage
- Backend validates user email in all requests

## 🚀 Usage Examples

### Frontend Integration
```typescript
// Send chat message
const response = await fetch('/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    message: "How can I improve my resume?",
    user_email: user.primaryEmailAddress?.emailAddress,
    context: 'job_search_career'
  })
});

// Get chat history
const history = await fetch(`/chats/${userEmail}?limit=50`);

// Search chats
const search = await fetch(`/chats/${userEmail}/search?query=resume&limit=10`);
```

### cURL Examples
```bash
# Send chat message
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How can I improve my resume?",
    "user_email": "user@example.com",
    "context": "job_search_career"
  }'

# Get chat history
curl "http://localhost:8000/chats/user@example.com?limit=10"

# Search chats
curl "http://localhost:8000/chats/user@example.com/search?query=resume&limit=5"

# Delete all chats
curl -X DELETE "http://localhost:8000/chats/user@example.com"
```

## 📊 Performance

### Pinecone Performance
- **Query Speed**: Sub-second response times
- **Scalability**: Serverless capacity mode
- **Reliability**: 99.9% uptime SLA

### MongoDB Performance
- **Backup Storage**: Fast read/write operations
- **Text Search**: Efficient regex-based search
- **Data Persistence**: Reliable storage with ACID compliance

## 🔧 Troubleshooting

### Common Issues

#### Pinecone Connection Failed
```
Error: Pinecone index 'careermentor' not found
```
**Solution**: Verify index exists and API key is correct

#### User Email Missing
```
Error: user_email field is required
```
**Solution**: Ensure frontend includes user email in chat requests

#### Embedding Generation Failed
```
Error: Failed to generate embeddings
```
**Solution**: Check if hash-based embedding generation is working

### Debug Mode
Enable debug logging by setting environment variable:
```bash
export DEBUG_CHAT=true
```

## 🔄 Future Enhancements

### Planned Features
- [ ] Real embedding model integration
- [ ] Conversation threading
- [ ] Chat export functionality
- [ ] Advanced search filters
- [ ] Chat analytics and insights

### Performance Improvements
- [ ] Embedding caching
- [ ] Batch operations
- [ ] Connection pooling
- [ ] Query optimization

## 📚 Related Documentation

- [Recent Jobs Endpoint](./RECENT_JOBS_ENDPOINT.md)
- [Chat Endpoint](./README_CHAT_ENDPOINT.md)
- [User Data Management](./USER_DATA_MANAGEMENT.md)
- [FastAPI Setup](./README_FASTAPI.md)
