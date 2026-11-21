import os
import time
import httpx

UMAMI_URL = os.environ.get("UMAMI_URL")
UMAMI_USERNAME = os.environ.get("UMAMI_USERNAME")
UMAMI_PASSWORD = os.environ.get("UMAMI_PASSWORD")

WEBSITE_ID = "779aee42-e79c-4289-b881-65d70df59e21"
_cached_count = None
_cached_at = 0
CACHE_SECONDS = 60 * 60


def _get_token():
    url  = f"{UMAMI_URL}/api/auth/login"
    response = httpx.post(url, json={"username": UMAMI_USERNAME, "password" : UMAMI_PASSWORD}, timeout=5)
    response.raise_for_status()
    return response.json()["token"]


def _get_stats(token):
    url = f"{UMAMI_URL}/api/websites/{WEBSITE_ID}/stats"
    response = httpx.get(url, headers={"Authorization" : f"Bearer {token}"}, params={"startAt" : 0, "endAt" : int(time.time() * 1000)}, timeout=5)
    response.raise_for_status()
    return response.json()

def get_student_count():
    global _cached_count, _cached_at
    if _cached_count is not None and CACHE_SECONDS > time.time() - _cached_at:
        return _cached_count

    try:
        token = _get_token()
        _cached_count = _get_stats(token)["visitors"]
        _cached_at = time.time()
        return _cached_count
    except Exception:
        return _cached_count

if __name__ == "__main__":
    print(get_student_count())
    print(get_student_count())