import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_chat_with_pinecone():
    print('🧪 Testing Chat with Pinecone Integration...\n')
    
    # Test user email
    test_email = "test@example.com"
    
    try:
        # Test 1: Send a chat message
        print('1. Testing chat message with user email...')
        chat_data = {
            "message": "How can I improve my resume for a software engineering position?",
            "user_email": test_email,
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:100]}...')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
            print(f'Response: {response.text}')
        print()
        
        # Test 2: Get user chat history
        print('2. Testing get user chat history...')
        response = requests.get(f'{BASE_URL}/chats/{test_email}?limit=10')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Retrieved {len(data["data"]["chats"])} chat messages')
            if data["data"]["chats"]:
                latest_chat = data["data"]["chats"][0]
                print(f'📝 Latest message: {latest_chat["message"][:50]}...')
                print(f'💬 Latest response: {latest_chat["response"][:50]}...')
                print(f'⏰ Timestamp: {latest_chat["timestamp"]}')
        else:
            print(f'❌ Failed to get chat history: {response.status_code}')
            print(f'Response: {response.text}')
        print()
        
        # Test 3: Search user chats
        print('3. Testing search user chats...')
        response = requests.get(f'{BASE_URL}/chats/{test_email}/search?query=resume&limit=5')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["chats"])} chat messages matching "resume"')
            if data["data"]["chats"]:
                for i, chat in enumerate(data["data"]["chats"][:3], 1):
                    print(f'   {i}. Score: {chat["score"]:.3f} - {chat["message"][:50]}...')
        else:
            print(f'❌ Failed to search chats: {response.status_code}')
            print(f'Response: {response.text}')
        print()
        
        # Test 4: Send another message to test conversation flow
        print('4. Testing second chat message...')
        chat_data = {
            "message": "What programming languages should I learn for web development?",
            "user_email": test_email,
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Second chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:100]}...')
        else:
            print(f'❌ Failed to get second chat response: {response.status_code}')
        print()
        
        # Test 5: Get updated chat history
        print('5. Testing updated chat history...')
        response = requests.get(f'{BASE_URL}/chats/{test_email}?limit=10')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Retrieved {len(data["data"]["chats"])} chat messages')
            print(f'📊 Total chats for user: {data["data"]["total"]}')
        else:
            print(f'❌ Failed to get updated chat history: {response.status_code}')
        print()
        
        print('🎉 Pinecone Chat Integration Test Completed!')
        
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def test_pinecone_connection():
    print('🔗 Testing Pinecone Connection...\n')
    
    try:
        # Test if the server is running
        response = requests.get(f'{BASE_URL}/health')
        if response.status_code == 200:
            print('✅ Server is running')
        else:
            print('❌ Server is not responding')
            return
        
        # Test chat endpoint without user email (should fail)
        print('\n2. Testing chat without user email (should fail)...')
        chat_data = {
            "message": "Test message",
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 422:  # Validation error
            print('✅ Correctly rejected request without user_email')
        else:
            print(f'❌ Unexpected response: {response.status_code}')
        
    except Exception as e:
        print(f'❌ Connection test failed: {str(e)}')

if __name__ == '__main__':
    test_pinecone_connection()
    print('\n' + '='*50 + '\n')
    test_chat_with_pinecone()
