import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:8000'

def test_resume_data_saving():
    print('🧪 Testing Resume Data Saving to Pinecone...\n')
    
    # Test user email
    test_email = "test@example.com"
    
    # Sample resume data
    sample_resume_data = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-555-123-4567",
        "skills": [
            "Python", "JavaScript", "React", "Node.js", "MongoDB", "AWS"
        ],
        "education": [
            {
                "degree": "Bachelor of Science in Computer Science",
                "institution": "University of Technology",
                "year": "2020"
            }
        ],
        "certifications": [
            {
                "name": "AWS Certified Solutions Architect",
                "issuer": "Amazon Web Services",
                "year": "2022"
            }
        ],
        "projects": [
            {
                "name": "E-commerce Platform",
                "description": "Full-stack web application built with React and Node.js",
                "technologies": ["React", "Node.js", "MongoDB"]
            }
        ],
        "experience": [
            {
                "title": "Software Engineer",
                "company": "Tech Corp",
                "duration": "2021-2023",
                "description": "Developed and maintained web applications"
            }
        ]
    }
    
    try:
        # Test 1: Save resume data
        print('1. Saving resume data to Pinecone...')
        save_data = {
            "user_email": test_email,
            "resume_data": sample_resume_data
        }
        
        response = requests.post(f'{BASE_URL}/resume-data', json=save_data)
        if response.status_code == 200:
            result = response.json()
            print(f'✅ Resume data saved successfully: {result["message"]}')
        else:
            print(f'❌ Failed to save resume data: {response.status_code}')
            print(f'Response: {response.text}')
        print()
        
        # Test 2: Retrieve resume data
        print('2. Retrieving resume data from Pinecone...')
        response = requests.get(f'{BASE_URL}/resume-data/{test_email}')
        if response.status_code == 200:
            result = response.json()
            if result["success"] and result["data"]["resume_data"]:
                retrieved_data = result["data"]["resume_data"]
                print(f'✅ Resume data retrieved successfully')
                print(f'   Name: {retrieved_data.get("name", "N/A")}')
                print(f'   Email: {retrieved_data.get("email", "N/A")}')
                print(f'   Skills: {len(retrieved_data.get("skills", []))} skills found')
                print(f'   Education: {len(retrieved_data.get("education", []))} entries')
                print(f'   Certifications: {len(retrieved_data.get("certifications", []))} entries')
                print(f'   Projects: {len(retrieved_data.get("projects", []))} entries')
            else:
                print(f'❌ No resume data found for user')
        else:
            print(f'❌ Failed to retrieve resume data: {response.status_code}')
        print()
        
        # Test 3: Verify data integrity
        print('3. Verifying data integrity...')
        if response.status_code == 200:
            result = response.json()
            if result["success"] and result["data"]["resume_data"]:
                retrieved_data = result["data"]["resume_data"]
                
                # Check if key fields match
                name_match = retrieved_data.get("name") == sample_resume_data["name"]
                email_match = retrieved_data.get("email") == sample_resume_data["email"]
                skills_match = len(retrieved_data.get("skills", [])) == len(sample_resume_data["skills"])
                
                if name_match and email_match and skills_match:
                    print('✅ Data integrity verified - all key fields match')
                else:
                    print('❌ Data integrity check failed')
                    print(f'   Name match: {name_match}')
                    print(f'   Email match: {email_match}')
                    print(f'   Skills count match: {skills_match}')
            else:
                print('❌ Cannot verify data integrity - no data retrieved')
        print()
        
        print('🎉 Resume Data Saving Test Completed!')
        
    except Exception as e:
        print(f'❌ Test failed: {str(e)}')

if __name__ == '__main__':
    test_resume_data_saving()
