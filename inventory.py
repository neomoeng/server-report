import json
import csv

def load_servers(filename="servers.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: servers.json not found. Please make sure the file is in the same folder.")
        return []

def count_servers(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1
    return running, stopped

def find_missing_owner(servers):
    missing = []
    for server in servers:
        tags = server.get("tags", {})
        if "owner" not in tags:
            missing.append(server["name"])
    return missing

def find_high_cpu(servers):
    flagged = []
    for server in servers:
        if server["cpu"] >= 80:
            flagged.append(server)
    return flagged

def save_report(flagged):
    with open("report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in flagged:
            writer.writerow([server["name"], server["env"], server["status"], server["cpu"]])

def main():
    servers = load_servers()
    if not servers:
        return
    running, stopped = count_servers(servers)
    missing_owner = find_missing_owner(servers)
    high_cpu_servers = find_high_cpu(servers)
    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owner)}")
    high_cpu_names = [s["name"] for s in high_cpu_servers]
    print(f"High CPU (80%+): {', '.join(high_cpu_names)}")
    save_report(high_cpu_servers)
    print("Report saved to report.csv")

main()