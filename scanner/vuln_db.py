VULN_DB = {
    "OpenSSH 7.2": "Outdated SSH version (CVE risk)",
    "Apache/2.4.49": "Path traversal vulnerability",
    "vsFTPd 2.3.4": "Backdoor vulnerability"
}

def check_vulns(banner):
    found = []

    if banner:
        for key in VULN_DB:
            if key in banner:
                found.append(VULN_DB[key])

    return found