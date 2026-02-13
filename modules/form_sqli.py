# modules/form_sqli.py

from core.form_engine import extract_forms, build_form_url
from core.requester import get
from config import SQLI_PAYLOADS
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

        info(f"Testing form at {action_url}")

        for input_name in inputs:

            for payload in SQLI_PAYLOADS:

                data = {field: "test" for field in inputs}
                data[input_name] = payload

                if method == "post":
                    response = get(action_url)  # baseline GET
                    try:
                        response = get(action_url)
                    except:
                        continue
                else:
                    response = get(action_url)

                if response and any(err in response.text.lower() for err in ["sql", "mysql", "syntax"]):
                    warning(f"Possible Form SQLi in '{input_name}'")

                    results.append({
                        "form_action": action_url,
                        "input": input_name,
                        "payload": payload,
                        "severity": "HIGH"
                    })

                    break

    return results if results else None
