import requests
import json

BASE_URL = 'http://localhost:8000'

def debug_pinecone():
    print('🔍 Debugging Pinecone Connection and Data...\n')
    
    # Test 1: Check if server is running
    print('1. Checking server health...')
    try:
        response = requests.get(f'{BASE_URL}/health')
        if response.status_code == 200:
            print('✅ Server is running')
        else:
            print(f'❌ Server health check failed: {response.status_code}')
            return
    except Exception as e:
        print(f'❌ Cannot connect to server: {e}')
        return
    print()
    
    # Test 2: Try to save a simple resume data
    print('2. Saving simple resume data...')
    test_email = "debug@test.com"
    simple_resume = {
        "name": "Debug User",
        "email": "debug@test.com",
        "skills": ["Python", "Testing"],
        "education": [],
        "certifications": [],
        "projects": []
    }
    
    try:
        response = requests.post(f'{BASE_URL}/resume-data', json={
            "user_email": test_email,
            "resume_data": simple_resume
        })
        print(f'Response status: {response.status_code}')
        print(f'Response body: {response.text}')
    except Exception as e:
        print(f'❌ Error saving data: {e}')
        return
    print()
    
    # Test 3: Try to retrieve the data
    print('3. Retrieving resume data...')
    try:
        response = requests.get(f'{BASE_URL}/resume-data/{test_email}')
        print(f'Response status: {response.status_code}')
        print(f'Response body: {response.text}')
    except Exception as e:
        print(f'❌ Error retrieving data: {e}')
        return
    print()
    
    print('🔍 Debug completed!')

if __name__ == '__main__':
    debug_pinecone()
