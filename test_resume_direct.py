import asyncio
import sys
import os

# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

async def test_resume_direct():
    print('🧪 Direct Testing of Resume Data Functions...\n')
    
    try:
        from src.core.database.chat_repository import ChatRepository
        
        # Initialize repository
        chat_repo = ChatRepository()
        
        # Test data
        test_email = "direct@test.com"
        test_resume_data = {
            "name": "Direct Test User",
            "email": "direct@test.com",
            "phone": "+1-555-123-4567",
            "skills": ["Python", "Testing", "Direct"],
            "education": [],
            "certifications": [],
            "projects": []
        }
        
        print('1. Testing resume data save...')
        success = await chat_repo.save_resume_data(test_email, test_resume_data)
        print(f'Save result: {success}')
        
        print('\n2. Testing resume data retrieval...')
        retrieved_data = await chat_repo.get_user_resume_data(test_email)
        print(f'Retrieved data: {retrieved_data}')
        
        if retrieved_data:
            print('✅ Resume data retrieved successfully!')
            print(f'Name: {retrieved_data.get("name")}')
            print(f'Skills: {retrieved_data.get("skills")}')
        else:
            print('❌ No resume data retrieved')
        
    except Exception as e:
        print(f'❌ Test failed: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    asyncio.run(test_resume_direct())
