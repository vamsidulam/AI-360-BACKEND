import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_rapidapi_integration():
    print('🧪 Testing RapidAPI Integration for Recent Jobs...\n')
    
    try:
        # Test 1: Get recent jobs with keyword
        print('1. Testing get recent jobs with keyword "python"...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?keyword=python&limit=5')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} Python jobs')
            print(f'📊 API Source: {data["data"]["api_source"]}')
            print(f'🔍 Query Params: {data["data"]["query_params"]}')
            
            # Show job details
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]}')
                print(f'      Location: {job["location"]}')
                print(f'      Posted: {job["posted_date"]}')
                if job.get("job_url"):
                    print(f'      URL: {job["job_url"]}')
        else:
            print('❌ Failed to get Python jobs')
        print()
        
        # Test 2: Get recent jobs with location
        print('2. Testing get recent jobs with location "San Francisco"...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?location=San Francisco&limit=3')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} jobs in San Francisco')
            print(f'📊 API Source: {data["data"]["api_source"]}')
            
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]}')
                print(f'      Location: {job["location"]}')
        else:
            print('❌ Failed to get San Francisco jobs')
        print()
        
        # Test 3: Get recent jobs with both keyword and location
        print('3. Testing get recent jobs with keyword "frontend" and location "Remote"...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?keyword=frontend&location=Remote&limit=3')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} remote frontend jobs')
            print(f'📊 API Source: {data["data"]["api_source"]}')
            
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]}')
                print(f'      Remote: {job["remote_friendly"]}')
        else:
            print('❌ Failed to get remote frontend jobs')
        print()
        
        # Test 4: Test fallback to mock data
        print('4. Testing fallback to mock data with invalid query...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?keyword=invalid_query_that_should_fail&limit=2')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Fallback working: Found {len(data["data"]["profiles"])} jobs')
            print(f'📊 API Source: {data["data"]["api_source"]}')
            
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]} (Mock Data)')
        else:
            print('❌ Fallback test failed')
        print()
        
        print('🎉 RapidAPI integration test completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_rapidapi_integration()
