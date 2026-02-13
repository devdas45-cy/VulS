# core/requester.py

import requests
from config import TIMEOUT, USER_AGENT
from core.utils import error


def get(url):
    try:
        headers = {"User-Agent": USER_AGENT}
        return requests.get(url, timeout=TIMEOUT, headers=headers)
    except requests.RequestException:
        error(f"GET request failed: {url}")
        return None


def post(url, data):
    try:
        headers = {"User-Agent": USER_AGENT}
        return requests.post(url, data=data, timeout=TIMEOUT, headers=headers)
    except requests.RequestException:
        error(f"POST request failed: {url}")
        return None
