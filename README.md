# Server Inventory Report

A simple Python tool that reads server data from JSON and generates a summary report in CSV.

## Files
- `inventory.py` - Main script that reads JSON and writes CSV
- `servers.json` - List of servers (name, OS, CPU, RAM, status)
- `report.csv` - Generated report

## How to Run
python inventory.py
## What it does
- Reads all servers from `servers.json`
- Counts total servers, running servers, and stopped servers
- Writes the summary to `report.csv`

## Example Output (report.csv)
total_servers,running,stopped
4,3,1
## Author
Neo Moeng