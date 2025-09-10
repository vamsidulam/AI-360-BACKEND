import requests
import json

BASE_URL = 'http://localhost:8000'

def test_pinecone_connection():
    print('🔍 Testing Pinecone Connection...\n')
    
    # Test 1: Send a chat message to see if Pinecone works for chat
    print('1. Testing chat message saving...')
    try:
        chat_data = {
            "message": "Test message for Pinecone",
            "user_email": "test@pinecone.com",
            "context": "test"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        print(f'Chat response status: {response.status_code}')
        if response.status_code == 200:
            print('✅ Chat message saved successfully')
        else:
            print(f'❌ Chat message failed: {response.text}')
    except Exception as e:
        print(f'❌ Chat test failed: {e}')
    print()
    
    # Test 2: Try to retrieve chat messages
    print('2. Testing chat message retrieval...')
    try:
        response = requests.get(f'{BASE_URL}/chats/test@pinecone.com?limit=5')
        print(f'Chat retrieval status: {response.status_code}')
        if response.status_code == 200:
            result = response.json()
            print(f'Chats found: {len(result.get("data", {}).get("chats", []))}')
        else:
            print(f'❌ Chat retrieval failed: {response.text}')
    except Exception as e:
        print(f'❌ Chat retrieval test failed: {e}')
    print()
    
    # Test 3: Try resume data again with more detailed logging
    print('3. Testing resume data with detailed logging...')
    try:
        # Save resume data
        resume_data = {
            "user_email": "detailed@test.com",
            "resume_data": {
                "name": "Detailed Test",
                "email": "detailed@test.com",
                "skills": ["Python", "Testing"]
            }
        }
        
        response = requests.post(f'{BASE_URL}/resume-data', json=resume_data)
        print(f'Save status: {response.status_code}')
        print(f'Save response: {response.text}')
        
        # Retrieve resume data
        response = requests.get(f'{BASE_URL}/resume-data/detailed@test.com')
        print(f'Retrieve status: {response.status_code}')
        print(f'Retrieve response: {response.text}')
        
    except Exception as e:
        print(f'❌ Detailed test failed: {e}')
    print()
    
    print('🔍 Pinecone Connection Test Completed!')

if __name__ == '__main__':
    test_pinecone_connection()
