"""
API Testing Script
Test all endpoints of the Fake News Detection API
"""

import requests
import json

API_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("\n" + "="*50)
    print("Testing Health Endpoint")
    print("="*50)
    
    response = requests.get(f"{API_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_model_info():
    """Test model info endpoint"""
    print("\n" + "="*50)
    print("Testing Model Info Endpoint")
    print("="*50)
    
    response = requests.get(f"{API_URL}/model-info")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_predict():
    """Test prediction endpoint"""
    print("\n" + "="*50)
    print("Testing Prediction Endpoint")
    print("="*50)
    
    test_cases = [
        {
            "text": "Scientists announce breakthrough in renewable energy technology at major research university",
            "expected": "REAL"
        },
        {
            "text": "SHOCKING: Aliens landed in New York City yesterday, government hiding truth from public!!!",
            "expected": "FAKE"
        },
        {
            "text": "You won't believe what this celebrity did! Click here for shocking photos and videos!",
            "expected": "FAKE"
        }
    ]
    
    all_passed = True
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print(f"Text: {test_case['text'][:80]}...")
        
        response = requests.post(
            f"{API_URL}/predict",
            json={"text": test_case['text']}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"Prediction: {result['prediction']}")
            print(f"Confidence: {result['confidence']:.2%}")
            print(f"Expected: {test_case['expected']}")
            
            if result['prediction'] == test_case['expected']:
                print("✅ PASSED")
            else:
                print("⚠️  Prediction differs from expected")
        else:
            print(f"❌ FAILED - Status Code: {response.status_code}")
            all_passed = False
    
    return all_passed

def test_batch_predict():
    """Test batch prediction endpoint"""
    print("\n" + "="*50)
    print("Testing Batch Prediction Endpoint")
    print("="*50)
    
    texts = [
        "Scientists discover new cancer treatment",
        "SHOCKING: Government conspiracy revealed!!!",
        "Stock market closes higher today"
    ]
    
    response = requests.post(
        f"{API_URL}/batch-predict",
        json=texts
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"Processed {result['count']} texts")
        for i, pred in enumerate(result['predictions'], 1):
            print(f"\n{i}. {texts[i-1][:60]}...")
            print(f"   Prediction: {pred['prediction']} ({pred['confidence']:.2%})")
        return True
    else:
        print(f"Response: {response.text}")
        return False

def test_invalid_input():
    """Test error handling"""
    print("\n" + "="*50)
    print("Testing Error Handling")
    print("="*50)
    
    # Test with too short text
    response = requests.post(
        f"{API_URL}/predict",
        json={"text": "short"}
    )
    
    print(f"Short text - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    return response.status_code == 422  # Validation error expected

def run_all_tests():
    """Run all API tests"""
    print("\n" + "="*60)
    print("🧪 FAKE NEWS DETECTION API - TEST SUITE")
    print("="*60)
    
    tests = [
        ("Health Check", test_health),
        ("Model Info", test_model_info),
        ("Prediction", test_predict),
        ("Batch Prediction", test_batch_predict),
        ("Error Handling", test_invalid_input)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            passed = test_func()
            results.append((test_name, passed))
        except Exception as e:
            print(f"\n❌ {test_name} failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")

if __name__ == "__main__":
    try:
        run_all_tests()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to API")
        print("Make sure the API is running:")
        print("  uvicorn api.main:app --reload")
