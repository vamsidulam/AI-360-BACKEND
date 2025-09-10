import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_recent_jobs():
    print('🧪 Testing Recent Jobs Endpoint (Last 24 Hours)...\n')
    
    try:
        # Test 1: Get recent jobs (default limit)
        print('1. Testing get recent jobs (default limit)...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} recent jobs')
            print(f'📊 Timeframe: {data["data"]["timeframe"]}')
            print(f'🕐 Current time: {data["data"]["current_time"]}')
            print(f'🕐 24 hours ago: {data["data"]["twenty_four_hours_ago"]}')
            
            # Show job details
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]} - Posted: {job["posted_date"]}')
        else:
            print('❌ Failed to get recent jobs')
        print()
        
        # Test 2: Get recent jobs with custom limit
        print('2. Testing get recent jobs with limit=3...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?limit=3')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Found {len(data["data"]["profiles"])} recent jobs (limited to 3)')
            for i, job in enumerate(data["data"]["profiles"], 1):
                print(f'   {i}. {job["title"]} at {job["company"]} - Posted: {job["posted_date"]}')
        else:
            print('❌ Failed to get recent jobs with limit')
        print()
        
        # Test 3: Get recent jobs with limit=1
        print('3. Testing get most recent job (limit=1)...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?limit=1')
        if response.status_code == 200:
            data = response.json()
            if data["data"]["profiles"]:
                job = data["data"]["profiles"][0]
                print(f'✅ Most recent job: {job["title"]} at {job["company"]}')
                print(f'   Location: {job["location"]}')
                print(f'   Salary: {job["salary"]}')
                print(f'   Posted: {job["posted_date"]}')
                print(f'   Remote: {job["remote_friendly"]}')
            else:
                print('ℹ️ No recent jobs found')
        else:
            print('❌ Failed to get most recent job')
        print()
        
        print('🎉 Recent jobs endpoint test completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_recent_jobs()
