import requests
import json

def test_single_chat():
    print('🧪 Testing Single Chat Request...\n')
    
    try:
        chat_data = {
            "message": "What are the best programming languages to learn in 2025?",
            "context": "job_search_career"
        }
        
        response = requests.post('http://localhost:8000/chat', json=chat_data)
        
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Success! Status: {response.status_code}')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response:')
            print('=' * 60)
            print(data["data"]["ai_response"])
            print('=' * 60)
        else:
            print(f'❌ Error: {response.status_code}')
            print(f'Response: {response.text}')
            
    except Exception as e:
        print(f'❌ Exception: {str(e)}')

if __name__ == '__main__':
    test_single_chat()
