# core/param_engine.py

from urllib.parse import urlparse, parse_qs, urlencode, urlunparse


class ParameterEngine:

    @staticmethod
    def extract_parameters(url):
        parsed = urlparse(url)
        query_params = parse_qs(parsed.query)

        # Convert values from list to single value
        clean_params = {k: v[0] for k, v in query_params.items()}

        return clean_params

    @staticmethod
    def inject_payload(url, param_name, payload):
        parsed = urlparse(url)
        query_params = parse_qs(parsed.query)

        if param_name not in query_params:
            return None

        query_params[param_name] = payload

        new_query = urlencode(query_params, doseq=False)

        new_url = urlunparse((
            parsed.scheme,
            parsed.netloc,
            parsed.path,
            parsed.params,
            new_query,
            parsed.fragment
        ))

        return new_url
