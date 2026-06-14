import requests

def fetch_cves(service: str):

    try:

        url = (
            "https://services.nvd.nist.gov/rest/json/cves/2.0"
        )

        params = {
            "keywordSearch": service
        }

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        data = response.json()

        vulnerabilities = []

        for vuln in data.get(
            "vulnerabilities",
            []
        )[:5]:

            cve = vuln["cve"]

            score = 0

            metrics = cve.get(
                "metrics",
                {}
            )

            if "cvssMetricV31" in metrics:

                score = metrics[
                    "cvssMetricV31"
                ][0]["cvssData"][
                    "baseScore"
                ]

            vulnerabilities.append({
                "cve":
                cve["id"],

                "cvss":
                score
            })

        return vulnerabilities

    except Exception as e:

        print("NVD Error:", e)

        return []