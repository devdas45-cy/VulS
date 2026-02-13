# modules/xss.py

from core.requester import get
from core.param_engine import ParameterEngine
from config import XSS_PAYLOADS
from core.utils import info, warning, success


def scan(url):
    results = []

    params = ParameterEngine.extract_parameters(url)

    if not params:
        return None

    info(f"Testing XSS on: {url}")

    baseline_response = get(url)
    if not baseline_response:
        return None

    for param in params:

        for payload in XSS_PAYLOADS:

            injected_url = ParameterEngine.inject_payload(url, param, payload)
            if not injected_url:
                continue

            test_response = get(injected_url)
            if not test_response:
                continue

            response_text = test_response.text

            if "VULS_XSS_TEST" in response_text:

                if payload in response_text:
                    severity = "HIGH"
                else:
                    severity = "LOW"

                warning(f"Possible XSS detected on parameter '{param}'")
                success(f"Payload reflected in response.")

                results.append({
                    "parameter": param,
                    "payload": payload,
                    "severity": severity,
                    "test_url": injected_url
                })

                break  # stop testing this parameter

    return results if results else None
