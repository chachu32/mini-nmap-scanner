import json

def save_report(data):
    # JSON
    with open("output/report.json", "w") as f:
        json.dump(data, f, indent=4)

    # Text
    with open("output/report.txt", "w") as f:
        for item in data:
            f.write(f"Port: {item['port']} ({item['service']})\n")
            f.write(f"Banner: {item['banner']}\n")

            if item['vulns']:
                for v in item['vulns']:
                    f.write(f"⚠️ {v}\n")
            else:
                f.write("No vulnerabilities found\n")

            f.write("\n")