# modules/form_xss.py

from core.form_engine import extract_forms, build_form_url
from core.requester import post
from config import XSS_PAYLOADS
from core.utils import info, warning


def scan(url):
    forms = extract_forms(url)
    if not forms:
        return None

    results = []

    for form in forms:
        action_url = build_form_url(url, form["action"])
        method = form["method"]
        inputs = form["inputs"]

        if method != "post":
            continue  # Only test POST forms for now

        info(f"Testing form XSS at {action_url}")

        for input_name in inputs:

            for payload in XSS_PAYLOADS:

                data = {field: "test" for field in inputs}
                data[input_name] = payload

                response = post(action_url, data)

                if not response:
                    continue

                if "VULS_XSS_TEST" in response.text:

                    severity = "HIGH" if payload in response.text else "LOW"

                    warning(f"Possible Form XSS in '{input_name}'")

                    results.append({
                        "form_action": action_url,
                        "input": input_name,
                        "payload": payload,
                        "severity": severity
                    })

                    break

    return results if results else None
