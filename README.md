cd ~/Desktop/new
cat > README.md << 'EOF'
# 🛡️ Mini SIEM Dashboard

A lightweight SIEM (Security Information and Event Management) tool that detects **SSH brute-force attacks** from Linux logs and visualizes them on a web dashboard.

![Dashboard](dashboard.png)

## Features
- Parses SSH failed-login events from system logs (`journalctl`)
- Stores events in SQLite
- Flags brute-force attempts (5+ failed logins from one IP)
- Flask dashboard with charts: top attacker IPs, targeted usernames, live alerts

## Tech Stack
Python, Flask, SQLite, Chart.js

## How to Run
```bash
sudo apt install python3-flask openssh-server -y
sudo systemctl start ssh

# generate fake failed logins (enter wrong passwords)
ssh fakeuser@localhost

# parse logs, then start dashboard
sudo python3 parser.py
python3 app.py
```
Open http://127.0.0.1:5000

## Tested On
Kali Linux (VirtualBox VM)

## Future Improvements
- Time-based charts (failed logins per hour)
- Email alerts
- IP geolocation map
- Windows event log support

## Author
Bhuvaneshwaran S (Bumblebee) | B.E. CSE (Cyber Security)
EOF
