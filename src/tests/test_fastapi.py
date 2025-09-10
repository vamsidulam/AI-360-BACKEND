import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_fastapi():
    print('🧪 Testing FastAPI Job Profiles API...\n')
    
    try:
        # Test 1: Health check
        print('1. Testing health check...')
        response = requests.get(f'{BASE_URL}/health')
        if response.status_code == 200:
            print('✅ Health check passed:', response.json()['status'])
        else:
            print('❌ Health check failed')
        print()
        
        # Test 2: Get all job profiles
        print('2. Testing get all job profiles...')
        response = requests.get(f'{BASE_URL}/jobprofiles')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Retrieved {len(data["data"]["profiles"])} job profiles')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to get job profiles')
        print()
        
        # Test 3: Search for developer profiles
        print('3. Testing search for developer profiles...')
        response = requests.get(f'{BASE_URL}/jobprofiles?query=developer&limit=5')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} developer profiles')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to search developer profiles')
        print()
        
        # Test 4: Get specific profile by ID
        print('4. Testing get profile by ID...')
        response = requests.get(f'{BASE_URL}/jobprofiles/1')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Retrieved profile: {data["data"]["title"]}')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to get profile by ID')
        print()
        
        # Test 5: Advanced search with experience level
        print('5. Testing advanced search with experience level...')
        response = requests.get(f'{BASE_URL}/jobprofiles/search?experience_level=senior&remote_friendly=true')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} senior remote profiles')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to perform advanced search')
        print()
        
        # Test 6: Search for remote positions
        print('6. Testing search for remote positions...')
        response = requests.get(f'{BASE_URL}/jobprofiles?location=remote&limit=3')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} remote positions')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to search remote positions')
        print()
        
        # Test 7: Search for junior positions
        print('7. Testing search for junior positions...')
        response = requests.get(f'{BASE_URL}/jobprofiles/search?experience_level=junior')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} junior positions')
            print(f'📊 Source: {data["source"]}')
        else:
            print('❌ Failed to search junior positions')
        print()
        
        # Display sample profile data
        print('📋 Sample Profile Data:')
        response = requests.get(f'{BASE_URL}/jobprofiles/1')
        if response.status_code == 200:
            profile = response.json()['data']
            print(f'   Title: {profile["title"]}')
            print(f'   Company: {profile["company"]}')
            print(f'   Location: {profile["location"]}')
            print(f'   Salary: {profile["salary"]}')
            print(f'   Experience Level: {profile["experience_level"]}')
            print(f'   Remote Friendly: {profile["remote_friendly"]}')
            print(f'   Skills: {", ".join(profile["skills"])}')
            print(f'   Requirements: {len(profile["requirements"])} requirements listed')
        
        print('\n🎉 All tests completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_fastapi()
