import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_chat_endpoint():
    print('🧪 Testing AI Chat Endpoint...\n')
    
    try:
        # Test 1: Job search related question
        print('1. Testing job search question...')
        chat_data = {
            "message": "How can I improve my resume for a software engineering position?",
            "context": "job_search_career"
        }
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:200]}...')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
        print()
        
        # Test 2: Interview preparation question
        print('2. Testing interview preparation question...')
        chat_data = {
            "message": "What are the most common interview questions for a data scientist role?",
            "context": "job_search_career"
        }
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:200]}...')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
        print()
        
        # Test 3: Career development question
        print('3. Testing career development question...')
        chat_data = {
            "message": "How can I transition from a junior developer to a senior developer?",
            "context": "job_search_career"
        }
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:200]}...')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
        print()
        
        # Test 4: General question (different context)
        print('4. Testing general question with different context...')
        chat_data = {
            "message": "What is the weather like today?",
            "context": "general"
        }
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:200]}...')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
        print()
        
        # Test 5: Salary negotiation question
        print('5. Testing salary negotiation question...')
        chat_data = {
            "message": "How should I negotiate my salary for a new job offer?",
            "context": "job_search_career"
        }
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Chat response generated successfully!')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 AI Response: {data["data"]["ai_response"][:200]}...')
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
        print()
        
        print('🎉 AI Chat endpoint test completed!')
        print(f'📚 API Documentation available at: {BASE_URL}/docs')
        
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def test_chat_with_full_response():
    print('\n🔍 Testing Chat with Full Response...\n')
    
    try:
        # Test with a comprehensive question
        print('1. Testing comprehensive career question...')
        chat_data = {
            "message": "I have 3 years of experience as a frontend developer. I want to become a full-stack developer. What skills should I learn and how long will it take?",
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            data = response.json()
            print(f'✅ Full chat response generated successfully!')
            print(f'🤖 AI Model: {data["data"]["ai_model"]}')
            print(f'📅 Generated at: {data["data"]["generated_at"]}')
            print(f'📝 User Message: {data["data"]["user_message"]}')
            print(f'💬 Full AI Response:')
            print('=' * 80)
            print(data["data"]["ai_response"])
            print('=' * 80)
        else:
            print(f'❌ Failed to get chat response: {response.status_code}')
            
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

def interactive_chat():
    print('\n💬 Interactive Chat Mode...\n')
    print('Type your message and press Enter. Type "quit" to exit.')
    print('=' * 50)
    
    try:
        while True:
            user_input = input('\nYou: ').strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print('Goodbye! 👋')
                break
            
            if not user_input:
                print('Please enter a message.')
                continue
            
            # Send message to API
            chat_data = {
                "message": user_input,
                "context": "job_search_career"
            }
            
            response = requests.post(f'{BASE_URL}/chat', json=chat_data)
            if response.status_code == 200:
                data = response.json()
                print(f'\n🤖 AI Assistant: {data["data"]["ai_response"]}')
            else:
                print(f'\n❌ Error: Failed to get response (Status: {response.status_code})')
                
    except KeyboardInterrupt:
        print('\n\nGoodbye! 👋')
    except requests.exceptions.ConnectionError:
        print('❌ Could not connect to the API. Make sure the server is running on port 8000.')
    except Exception as e:
        print(f'❌ Error: {str(e)}')

if __name__ == '__main__':
    test_chat_endpoint()
    test_chat_with_full_response()
    
    # Uncomment the line below to enable interactive chat mode
    # interactive_chat()
