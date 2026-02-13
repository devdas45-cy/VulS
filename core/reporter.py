# core/reporter.py

import json
from datetime import datetime
import os


def save_report(results, target):

    if not os.path.exists("reports"):
        os.makedirs("reports")

    safe_target = target.replace("http://", "").replace("https://", "").replace("/", "_")

    json_filename = f"reports/report_{safe_target}.json"
    html_filename = f"reports/report_{safe_target}.html"

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    data = {
        "target": target,
        "scan_time": scan_time,
        "results": results
    }

    # Save JSON
    with open(json_filename, "w") as f:
        json.dump(data, f, indent=4)

    # Save HTML
    generate_html_report(html_filename, data)

    print(f"\nJSON Report saved to {json_filename}")
    print(f"HTML Report saved to {html_filename}")


def generate_html_report(filename, data):

    total_vulns = 0
    for url in data["results"]:
        if isinstance(data["results"][url], dict):
            for vuln_type in data["results"][url]:
                total_vulns += len(data["results"][url][vuln_type])

    html_content = f"""
    <html>
    <head>
        <title>VulS Scan Report</title>
        <style>
            body {{ font-family: Arial; background-color: #f4f4f4; padding: 20px; }}
            h1 {{ color: #d62828; }}
            .section {{ background: white; padding: 15px; margin-bottom: 20px; border-radius: 5px; }}
            .HIGH {{ color: red; font-weight: bold; }}
            .MEDIUM {{ color: orange; font-weight: bold; }}
            .LOW {{ color: green; font-weight: bold; }}
            .url {{ font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>VulS Scan Report</h1>
        <div class="section">
            <p><strong>Target:</strong> {data["target"]}</p>
            <p><strong>Scan Time:</strong> {data["scan_time"]}</p>
            <p><strong>Total Vulnerabilities:</strong> {total_vulns}</p>
        </div>
    """

    for url, findings in data["results"].items():

        if url == "PORT_SCAN":
            html_content += f"""
            <div class="section">
                <h2>Port Scan Results</h2>
                <p>IP: {findings.get("ip")}</p>
                <p>Open Ports: {', '.join(map(str, findings.get("open_ports", [])))}</p>
            </div>
            """
            continue

        html_content += f"""
        <div class="section">
            <div class="url">URL: {url}</div>
        """

        for vuln_type, details in findings.items():

            html_content += f"<h3>{vuln_type}</h3><ul>"

            for item in details:
                severity = item.get("severity", "UNKNOWN")

                html_content += f"""
                <li>
                    Parameter/Input: {item.get("parameter", item.get("input", "N/A"))}<br>
                    Payload: {item.get("payload")}<br>
                    Severity: <span class="{severity}">{severity}</span>
                </li>
                """

            html_content += "</ul>"

        html_content += "</div>"

    html_content += """
    </body>
    </html>
    """

    with open(filename, "w") as f:
        f.write(html_content)
