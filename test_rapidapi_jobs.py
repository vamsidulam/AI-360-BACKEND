#!/usr/bin/env python3
"""
Test script for RapidAPI job search integration
"""

import requests
import json
from datetime import datetime

# Configuration
RAPIDAPI_KEY = '457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5'
RAPIDAPI_HOST = 'job-search-api1.p.rapidapi.com'
BASE_URL = 'http://localhost:8000'

def test_rapidapi_direct():
    """Test RapidAPI directly"""
    print("🧪 Testing RapidAPI Direct Connection...")
    
    url = "https://job-search-api1.p.rapidapi.com/search"
    
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST
    }
    
    params = {
        "query": "python developer",
        "page": "1",
        "num_pages": "1"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            jobs = data.get("data", [])
            print(f"✅ RapidAPI Direct Test: Found {len(jobs)} jobs")
            
            if jobs:
                print("Sample job data:")
                job = jobs[0]
                print(f"  Title: {job.get('job_title', 'N/A')}")
                print(f"  Company: {job.get('employer_name', 'N/A')}")
                print(f"  Location: {job.get('job_city', 'N/A')}, {job.get('job_state', 'N/A')}")
                print(f"  Posted: {job.get('job_posted_at_datetime_utc', 'N/A')}")
                print(f"  URL: {job.get('job_google_link', 'N/A')}")
        else:
            print(f"❌ RapidAPI Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ RapidAPI Direct Test Failed: {e}")

def test_endpoint_integration():
    """Test the integrated endpoint"""
    print("\n🧪 Testing Integrated Endpoint...")
    
    try:
        # Test 1: Basic recent jobs
        print("1. Testing basic recent jobs...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?limit=3')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {len(data['data']['profiles'])} jobs")
            print(f"📊 API Source: {data['data']['api_source']}")
            print(f"🔍 Query Params: {data['data']['query_params']}")
        else:
            print(f"❌ Endpoint Error: {response.status_code}")
        
        # Test 2: With keyword
        print("\n2. Testing with keyword 'python'...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?keyword=python&limit=2')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {len(data['data']['profiles'])} Python jobs")
            print(f"📊 API Source: {data['data']['api_source']}")
        else:
            print(f"❌ Endpoint Error: {response.status_code}")
        
        # Test 3: With location
        print("\n3. Testing with location 'San Francisco'...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?location=San Francisco&limit=2')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {len(data['data']['profiles'])} SF jobs")
            print(f"📊 API Source: {data['data']['api_source']}")
        else:
            print(f"❌ Endpoint Error: {response.status_code}")
        
        # Test 4: With both keyword and location
        print("\n4. Testing with keyword 'frontend' and location 'Remote'...")
        response = requests.get(f'{BASE_URL}/jobprofiles/recent?keyword=frontend&location=Remote&limit=2')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {len(data['data']['profiles'])} remote frontend jobs")
            print(f"📊 API Source: {data['data']['api_source']}")
        else:
            print(f"❌ Endpoint Error: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the API. Make sure the server is running on port 8000.")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")

def main():
    print("🚀 RapidAPI Job Search Integration Test")
    print("=" * 50)
    
    # Test RapidAPI directly first
    test_rapidapi_direct()
    
    # Test the integrated endpoint
    test_endpoint_integration()
    
    print("\n" + "=" * 50)
    print("🎉 Test completed!")
    print(f"📚 API Documentation: {BASE_URL}/docs")

if __name__ == "__main__":
    main()
