"""
API Test Script - Test all endpoints
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_api():
    """Test all API endpoints"""
    print("=" * 60)
    print("API ENDPOINT TESTS")
    print("=" * 60)
    
    # Test 1: Root endpoint
    print("\n1. Testing root endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 2: Get all candidates
    print("\n2. Testing GET /api/candidates...")
    try:
        response = requests.get(f"{BASE_URL}/api/candidates")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {data.get('count', 0)} candidates")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 3: Search candidates
    print("\n3. Testing GET /api/search?skill=python...")
    try:
        response = requests.get(f"{BASE_URL}/api/search", params={'skill': 'python'})
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {data.get('count', 0)} candidates with Python skill")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("Note: To test file upload, use:")
    print('curl -X POST -F "file=@your_resume.pdf" http://localhost:5000/api/upload')
    print("=" * 60)

if __name__ == "__main__":
    print("\n⚠️  Make sure the Flask server is running (python app.py)")
    input("Press Enter to continue...")
    test_api()
