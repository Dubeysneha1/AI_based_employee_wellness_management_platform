import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"

class APIClient:
    @staticmethod
    def check_health():
        try:
            res = requests.get(f"{BASE_URL}/health", timeout=3)
            return res.status_code == 200, res.json()
        except Exception as e:
            return False, {"error": str(e)}

    @staticmethod
    def submit_checkin(payload: dict):
        try:
            res = requests.post(f"{BASE_URL}/wellness/checkin", json=payload, timeout=5)
            return res.status_code == 200 or res.status_code == 201, res.json()
        except Exception as e:
            return False, {"error": str(e)}