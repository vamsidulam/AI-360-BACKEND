import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_roadmap_endpoint():
    print('🧪 Testing Career Roadmap Endpoint (Gemini AI)...\n')
    
    try:
        # Test 1: Get roadmap for Software Engineer (using job title only)
        print('1. Testing roadmap for Software Engineer (job title only)...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap?job_title=Software Engineer')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap generated for: {data["data"]["job_title"]}')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📅 Generated at: {data["data"]["generated_at"]}')
            print(f'📝 Roadmap preview: {data["data"]["roadmap"][:200]}...')
        else:
            print(f'❌ Failed to generate roadmap: {response.status_code}')
        print()
        
        # Test 2: Get roadmap for Frontend Developer with custom parameters
        print('2. Testing roadmap for Frontend Developer with custom parameters...')
        params = {
            'job_title': 'Frontend Developer',
            'description': 'Create beautiful and responsive user interfaces',
            'skills': 'React, JavaScript, CSS, HTML, TypeScript',
            'requirements': '3+ years experience, Strong CSS skills, Modern JavaScript knowledge'
        }
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap', params=params)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap generated for: {data["data"]["job_title"]}')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📝 Roadmap preview: {data["data"]["roadmap"][:200]}...')
        else:
            print(f'❌ Failed to generate roadmap: {response.status_code}')
        print()
        
        # Test 3: Get roadmap for Data Scientist (using mock data lookup)
        print('3. Testing roadmap for Data Scientist (mock data lookup)...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap?job_title=Data Scientist')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap generated for: {data["data"]["job_title"]}')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📊 Input data found: {len(data["data"]["input_data"]["skills"])} skills')
            print(f'📝 Roadmap preview: {data["data"]["roadmap"][:200]}...')
        else:
            print(f'❌ Failed to generate roadmap: {response.status_code}')
        print()
        
        # Test 4: Test with a job title that doesn't exist in mock data
        print('4. Testing roadmap for DevOps Engineer (not in mock data)...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap?job_title=DevOps Engineer')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap generated for: {data["data"]["job_title"]}')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📝 Roadmap preview: {data["data"]["roadmap"][:200]}...')
        else:
            print(f'❌ Failed to generate roadmap: {response.status_code}')
        print()
        
        print('🎉 Career roadmap endpoint test completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def test_roadmap_with_full_data():
    print('\n🔍 Testing Roadmap with Full Job Data...\n')
    
    try:
        # Get a recent job first
        print('1. Getting a recent job to use its data...')
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?limit=1')
        if response.status_code == 200:
            job_data = response.json()
            if job_data["data"]["profiles"]:
                job = job_data["data"]["profiles"][0]
                print(f'✅ Found job: {job["title"]} at {job["company"]}')
                
                # Use this job's data to generate roadmap
                print(f'\n2. Generating roadmap for {job["title"]} using full job data...')
                params = {
                    'job_title': job["title"],
                    'description': job["description"],
                    'skills': ', '.join(job["skills"]),
                    'requirements': ', '.join(job["requirements"])
                }
                
                roadmap_response = requests.get(f'{BASE_URL}/jobprofiles/roadmap', params=params)
                if roadmap_response.status_code == 200:
                    roadmap_data = roadmap_response.json()
                    print(f'✅ Roadmap generated successfully!')
                    print(f'🤖 AI Model: {roadmap_data["data"]["ai_model"]}')
                    print(f'📝 Full roadmap:')
                    print('=' * 80)
                    print(roadmap_data["data"]["roadmap"])
                    print('=' * 80)
                else:
                    print(f'❌ Failed to generate roadmap: {roadmap_response.status_code}')
            else:
                print('❌ No recent jobs found')
        else:
            print('❌ Failed to get recent jobs')
            
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_roadmap_endpoint()
    test_roadmap_with_full_data()
