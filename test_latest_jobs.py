#!/usr/bin/env python3
"""
Simple test script for the latest jobs endpoint (India)
"""

import requests
import json

BASE_URL = 'http://localhost:8000'

def test_latest_jobs():
    print("🧪 Testing Latest Jobs Endpoint (India)...")
    
    try:
        # Test 1: Get latest jobs (default)
        print("1. Testing GET /jobprofiles/recent (default)...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent')
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Found {len(data['data']['profiles'])} latest jobs from India")
            print(f"📊 API Source: {data['data']['api_source']}")
            print(f"🔍 Query Params: {data['data']['query_params']}")
            
            # Show first few jobs
            for i, job in enumerate(data['data']['profiles'][:3], 1):
                print(f"   {i}. {job['title']} at {job['company']}")
                print(f"      Location: {job['location']}")
                print(f"      Posted: {job['posted_date']}")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
        
        print()
        
        # Test 2: Get 5 latest jobs
        print("2. Testing GET /jobprofiles/recent?limit=5...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?limit=5')
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Found {len(data['data']['profiles'])} latest jobs from India (limited to 5)")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
        
        print()
        
        # Test 3: Health check
        print("3. Testing health endpoint...")
        response = requests.get(f'{BASE_URL}/health')
        
        if response.status_code == 200:
            print("✅ Server is healthy!")
        else:
            print(f"❌ Health check failed: {response.status_code}")
        
        print("\n🎉 Test completed!")
        print(f"📚 API Documentation: {BASE_URL}/docs")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server. Make sure it's running on port 8000.")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")

if __name__ == "__main__":
    test_latest_jobs()
