cd ~/Desktop/new
cat > README.md << 'EOF'
# 🛡️ Mini SIEM Dashboard

A lightweight SIEM (Security Information and Event Management) tool that detects **SSH brute-force attacks** from Linux logs and visualizes them on a web dashboard.

<img width="1920" height="980" alt="VirtualBox_kali-linux-2026 3-virtualbox-amd64_13_12_2026_22_19_15" src="https://github.com/user-attachments/assets/5f59a672-6246-49b7-aa74-1dc72449ad70" />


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
