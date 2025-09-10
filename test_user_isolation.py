import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_user_isolation():
    print('🧪 Testing User Chat Isolation...\n')
    
    # Test with two different user emails
    user1_email = "axy@gmail.com"
    user2_email = "byc@gmail.com"
    
    try:
        # Test 1: Send chat message for user1
        print('1. Sending chat message for user1 (axy@gmail.com)...')
        chat_data = {
            "message": "This is a test message from user1",
            "user_email": user1_email,
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            print(f'✅ Chat message sent successfully for {user1_email}')
        else:
            print(f'❌ Failed to send chat message for {user1_email}: {response.status_code}')
        print()
        
        # Test 2: Send chat message for user2
        print('2. Sending chat message for user2 (byc@gmail.com)...')
        chat_data = {
            "message": "This is a test message from user2",
            "user_email": user2_email,
            "context": "job_search_career"
        }
        
        response = requests.post(f'{BASE_URL}/chat', json=chat_data)
        if response.status_code == 200:
            print(f'✅ Chat message sent successfully for {user2_email}')
        else:
            print(f'❌ Failed to send chat message for {user2_email}: {response.status_code}')
        print()
        
        # Test 3: Get chat history for user1
        print('3. Getting chat history for user1 (axy@gmail.com)...')
        response = requests.get(f'{BASE_URL}/chats/{user1_email}?limit=10')
        if response.status_code == 200:
            data = response.json()
            user1_chats = data["data"]["chats"]
            print(f'✅ Retrieved {len(user1_chats)} chat messages for {user1_email}')
            for i, chat in enumerate(user1_chats, 1):
                print(f'   {i}. Message: {chat["message"][:50]}...')
        else:
            print(f'❌ Failed to get chat history for {user1_email}: {response.status_code}')
        print()
        
        # Test 4: Get chat history for user2
        print('4. Getting chat history for user2 (byc@gmail.com)...')
        response = requests.get(f'{BASE_URL}/chats/{user2_email}?limit=10')
        if response.status_code == 200:
            data = response.json()
            user2_chats = data["data"]["chats"]
            print(f'✅ Retrieved {len(user2_chats)} chat messages for {user2_email}')
            for i, chat in enumerate(user2_chats, 1):
                print(f'   {i}. Message: {chat["message"][:50]}...')
        else:
            print(f'❌ Failed to get chat history for {user2_email}: {response.status_code}')
        print()
        
        # Test 5: Verify isolation - user1 should not see user2's chats
        print('5. Verifying user isolation...')
        print(f'   User1 ({user1_email}) has {len(user1_chats)} chats')
        print(f'   User2 ({user2_email}) has {len(user2_chats)} chats')
        
        # Check if user1's chats contain user2's message
        user1_messages = [chat["message"] for chat in user1_chats]
        user2_messages = [chat["message"] for chat in user2_chats]
        
        user1_has_user2_message = any("user2" in msg for msg in user1_messages)
        user2_has_user1_message = any("user1" in msg for msg in user2_messages)
        
        if not user1_has_user2_message and not user2_has_user1_message:
            print('✅ User isolation working correctly - users can only see their own chats!')
        else:
            print('❌ User isolation failed - users can see other users\' chats!')
            if user1_has_user2_message:
                print('   User1 can see user2\'s messages')
            if user2_has_user1_message:
                print('   User2 can see user1\'s messages')
        print()
        
        # Test 6: Search isolation - user1 should not find user2's chats
        print('6. Testing search isolation...')
        response = requests.get(f'{BASE_URL}/chats/{user1_email}/search?query=user2&limit=5')
        if response.status_code == 200:
            data = response.json()
            search_results = data["data"]["chats"]
            print(f'   User1 search for "user2" returned {len(search_results)} results')
            if len(search_results) == 0:
                print('✅ Search isolation working - user1 cannot find user2\'s chats')
            else:
                print('❌ Search isolation failed - user1 can find user2\'s chats')
        print()
        
        print('🎉 User Isolation Test Completed!')
        
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_user_isolation()
