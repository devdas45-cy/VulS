# modules/sqli.py

from core.requester import get
from core.param_engine import ParameterEngine
from config import SQLI_PAYLOADS
from core.utils import info, warning, success


SQL_ERROR_PATTERNS = [
    "sql syntax",
    "mysql",
    "syntax error",
    "warning: mysql",
    "unclosed quotation",
    "quoted string not properly terminated",
    "pdoexception",
]


def detect_sql_error(response_text):
    text = response_text.lower()
    for pattern in SQL_ERROR_PATTERNS:
        if pattern in text:
            return True
    return False


def scan(url):
    results = []

    params = ParameterEngine.extract_parameters(url)

    if not params:
        return None

    info(f"Testing SQLi on: {url}")

    baseline_response = get(url)
    if not baseline_response:
        return None

    baseline_length = len(baseline_response.text)

    for param in params:

        for payload in SQLI_PAYLOADS:

            injected_url = ParameterEngine.inject_payload(url, param, payload)

            if not injected_url:
                continue

            test_response = get(injected_url)
            if not test_response:
                continue

            test_length = len(test_response.text)

            # Detection logic
            error_detected = detect_sql_error(test_response.text)
            length_diff = abs(test_length - baseline_length)

            if error_detected or length_diff > 100:

                severity = "HIGH" if error_detected else "MEDIUM"

                warning(f"Possible SQLi detected on parameter '{param}'")
                success(f"Payload: {payload}")

                results.append({
                    "parameter": param,
                    "payload": payload,
                    "severity": severity,
                    "error_detected": error_detected,
                    "length_difference": length_diff,
                    "test_url": injected_url
                })

                break  # stop testing this parameter after detection

    return results if results else None
