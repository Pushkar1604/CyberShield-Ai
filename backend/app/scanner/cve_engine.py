def get_cves(service: str):

    cve_database = {

        "ssh": [
            {
                "cve": "CVE-2024-6387",
                "severity": "Critical",
                "cvss": 9.8
            }
        ],

        "http": [
            {
                "cve": "CVE-2021-41773",
                "severity": "Critical",
                "cvss": 9.8
            }
        ],

        "ftp": [
            {
                "cve": "CVE-2011-2523",
                "severity": "Critical",
                "cvss": 10.0
            }
        ],

        "telnet": [
            {
                "cve": "CVE-2020-10188",
                "severity": "High",
                "cvss": 8.1
            }
        ]
    }

    return cve_database.get(
        service.lower(),
        []
    )