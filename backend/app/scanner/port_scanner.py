import nmap
from app.services.cve_service import (fetch_cves)

def scan_target(target: str):

    try:

        scanner = nmap.PortScanner()

        scanner.scan(
            hosts=target,
            arguments="-F"
        )

        print("ALL HOSTS:", scanner.all_hosts())

        hosts = scanner.all_hosts()

        if len(hosts) == 0:
            return {
                "error": "Host not found"
            }

        host = hosts[0]

        results = []

        for protocol in scanner[host].all_protocols():

            ports = scanner[host][protocol].keys()

            for port in ports:

                service_name = scanner[host][protocol][port]["name"]
                cves = fetch_cves(service_name)
                results.append({
                    "port": port,
                    "service": service_name,
                    "cves": cves
                })

        return {
            "host": host,
            "status": scanner[host].state(),
            "ports": results
        }

    except Exception as e:

        print("SCAN ERROR:", str(e))

        return {
            "error": str(e)
        }