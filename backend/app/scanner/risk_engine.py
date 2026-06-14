def calculate_risk(ports):

    score = 0

    vulnerabilities = []

    for port in ports:

        if port["port"] in [
            21,
            22,
            23,
            80,
            443,
            445
        ]:
            score += 10

        for cve in port.get(
            "cves",
            []
        ):

            vulnerabilities.append(
                cve
            )

            score += min(
                int(cve["cvss"]),
                10
            )

    if score >= 70:
        severity = "Critical"

    elif score >= 50:
        severity = "High"

    elif score >= 25:
        severity = "Medium"

    else:
        severity = "Low"

    return {
        "risk_score": score,
        "severity": severity,
        "vulnerabilities":
        vulnerabilities
    }