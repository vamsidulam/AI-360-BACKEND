import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_roadmap_image_endpoint():
    print('🧪 Testing Career Roadmap Image Endpoint (Kroki API)...\n')
    
    try:
        # Test 1: Get roadmap image for Software Engineer
        print('1. Testing roadmap image for Software Engineer...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap/image?job_title=Software Engineer')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap image generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'🎨 Image Service: {data["data"]["image_service"]}')
            print(f'📝 Job Title: {data["data"]["job_title"]}')
            print(f'🖼️ Flowchart Image URL: {data["data"]["flowchart_image_url"]}')
            print(f'📊 Mermaid Code Length: {len(data["data"]["mermaid_code"])} characters')
        else:
            print(f'❌ Failed to generate roadmap image: {response.status_code}')
            print(f'Response: {response.text}')
        print()
        
        # Test 2: Get roadmap image for Data Scientist with custom parameters
        print('2. Testing roadmap image for Data Scientist with custom parameters...')
        params = {
            'job_title': 'Data Scientist',
            'description': 'Analyze data and build machine learning models',
            'skills': 'Python, R, SQL, Machine Learning, Statistics',
            'requirements': 'Master degree, 3+ years experience, Strong analytical skills'
        }
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap/image', params=params)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap image generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'🎨 Image Service: {data["data"]["image_service"]}')
            print(f'📝 Job Title: {data["data"]["job_title"]}')
            print(f'🖼️ Flowchart Image URL: {data["data"]["flowchart_image_url"]}')
        else:
            print(f'❌ Failed to generate roadmap image: {response.status_code}')
        print()
        
        # Test 3: Get roadmap image for Frontend Developer
        print('3. Testing roadmap image for Frontend Developer...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap/image?job_title=Frontend Developer')
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Roadmap image generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'🎨 Image Service: {data["data"]["image_service"]}')
            print(f'📝 Job Title: {data["data"]["job_title"]}')
            print(f'🖼️ Flowchart Image URL: {data["data"]["flowchart_image_url"]}')
        else:
            print(f'❌ Failed to generate roadmap image: {response.status_code}')
        print()
        
        print('🎉 Career roadmap image endpoint test completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def test_roadmap_image_with_full_data():
    print('\n🔍 Testing Roadmap Image with Full Data...\n')
    
    try:
        # Test with a comprehensive job
        print('1. Testing roadmap image for Machine Learning Engineer...')
        params = {
            'job_title': 'Machine Learning Engineer',
            'description': 'Build and deploy machine learning models at scale. Work with cutting-edge AI technologies.',
            'skills': 'Python, TensorFlow, PyTorch, AWS, Kubernetes, MLOps',
            'requirements': '5+ years of ML/AI experience, Strong Python programming skills, Experience with TensorFlow, PyTorch'
        }
        
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap/image', params=params)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Full roadmap image generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'🎨 Image Service: {data["data"]["image_service"]}')
            print(f'📅 Generated at: {data["data"]["generated_at"]}')
            print(f'📝 Job Title: {data["data"]["job_title"]}')
            print(f'🖼️ Flowchart Image URL: {data["data"]["flowchart_image_url"]}')
            print(f'📊 Mermaid Code Preview:')
            print('=' * 80)
            print(data["data"]["mermaid_code"][:500] + '...' if len(data["data"]["mermaid_code"]) > 500 else data["data"]["mermaid_code"])
            print('=' * 80)
        else:
            print(f'❌ Failed to generate roadmap image: {response.status_code}')
            print(f'Response: {response.text}')
            
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def test_kroki_url_access():
    print('\n🔗 Testing Kroki URL Access...\n')
    
    try:
        # First get a roadmap image
        print('1. Getting roadmap image URL...')
        response = requests.get(f'{BASE_URL}/jobprofiles/roadmap/image?job_title=Software Engineer')
        if response.status_code == 200:
            data = response.json()
            kroki_url = data["data"]["flowchart_image_url"]
            print(f'✅ Got Kroki URL: {kroki_url}')
            
            # Test accessing the image
            print('2. Testing image access...')
            img_response = requests.get(kroki_url)
            if img_response.status_code == 200:
                print(f'✅ Image accessible! Content-Type: {img_response.headers.get("content-type", "unknown")}')
                print(f'📏 Image size: {len(img_response.content)} bytes')
            else:
                print(f'❌ Image not accessible: {img_response.status_code}')
        else:
            print(f'❌ Failed to get roadmap image: {response.status_code}')
            
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_roadmap_image_endpoint()
    test_roadmap_image_with_full_data()
    test_kroki_url_access()
