import requests

def run_tests():
    base_url = "http://localhost:8010"
    
    try:
        print("Test 1: POST /travel/info without Auth (Expect 401)")
        payload = {
            "countryFrom": "USA",
            "countryTo": "Germany",
            "iscapital": True,
            "isweather": False,
            "iscurrency": False
        }
        try:
            resp = requests.post(f"{base_url}/travel/info", json=payload)
            print(f"Status Code: {resp.status_code}")
            print(f"Response: {resp.text}")
        except Exception as e:
            print(f"Request failed: {e}")

        print("\nTest 2: POST /travel/info with Invalid Payload (Expect 400)")
        payload_invalid = {
            "countryFrom": "USA" 
        }
        try:
            resp = requests.post(f"{base_url}/travel/info", json=payload_invalid, headers={"access_token": "user1"})
            print(f"Status Code: {resp.status_code}")
            print(f"Response: {resp.text}")
        except Exception as e:
            print(f"Request failed: {e}")

        print("\nTest 3: GET /users/statistics as User (Expect 403)")
        try:
            resp = requests.get(f"{base_url}/users/statistics", headers={"access_token": "user1"})
            print(f"Status Code: {resp.status_code}")
            print(f"Response: {resp.text}")
        except Exception as e:
            print(f"Request failed: {e}")
    except Exception:
        pass

if __name__ == "__main__":
    run_tests()