import json
from urllib import request
from urllib.error import HTTPError, URLError

BASE_URL = "https://invalid/api/learner"
BEARER_TOKEN = "OFFLINE_TOKEN"

HEADERS = {
    "Authorization": f"Bearer {BEARER_TOKEN}",
    "Content-Type": "application/json"
}


def _send(method, url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = request.Request(url, data=data, headers=HEADERS, method=method)
    try:
        with request.urlopen(req, timeout=10) as response:
            status = response.status
            body = response.read()
            parsed = json.loads(body.decode("utf-8")) if body else None
            return status, parsed
    except HTTPError as exc:
        return exc.code, None
    except URLError as exc:
        raise RuntimeError(str(exc.reason)) from exc


def get_learner(learner_id):
    """GET one learner record"""
    try:
        status, data = _send("GET", f"{BASE_URL}/{learner_id}")
        if status == 200:
            return data

        print(f"GET failed: {status}")
        return None
    except RuntimeError as e:
        print(f"GET error: {e}")
        return None


def post_learner():
    """POST a new learner record"""
    payload = {
        "learner_id": "L001",
        "name": "John Smith",
        "programme": "IT",
        "quiz_mark": 85
    }

    try:
        status, data = _send("POST", BASE_URL, payload)
        if status in (200, 201):
            return data

        print(f"POST failed: {status}")
        return None
    except RuntimeError as e:
        print(f"POST error: {e}")
        return None


def put_learner(learner_id):
    """PUT update an existing learner"""
    payload = {
        "name": "Updated Name",
        "programme": "Networking",
        "quiz_mark": 90
    }

    try:
        status, data = _send("PUT", f"{BASE_URL}/{learner_id}", payload)
        if status == 200:
            return data

        print(f"PUT failed: {status}")
        return None
    except RuntimeError as e:
        print(f"PUT error: {e}")
        return None


def delete_learner(learner_id):
    """DELETE a learner"""
    try:
        status, _ = _send("DELETE", f"{BASE_URL}/{learner_id}")
        if status in (200, 204):
            print("Learner deleted")
            return True

        print(f"DELETE failed: {status}")
        return False
    except RuntimeError as e:
        print(f"DELETE error: {e}")
        return False