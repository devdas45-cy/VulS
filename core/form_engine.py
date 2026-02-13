# core/form_engine.py

from bs4 import BeautifulSoup
from urllib.parse import urljoin
from core.requester import get


def extract_forms(url):
    response = get(url)
    if not response:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    forms = []

    for form in soup.find_all("form"):

        action = form.get("action")
        method = form.get("method", "get").lower()

        inputs = []
        for input_tag in form.find_all("input"):
            name = input_tag.get("name")
            if name:
                inputs.append(name)

        form_details = {
            "action": action,
            "method": method,
            "inputs": inputs
        }

        forms.append(form_details)

    return forms


def build_form_url(base_url, action):
    return urljoin(base_url, action)
