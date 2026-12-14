# 🛡️ Mini SIEM Dashboard

A lightweight SIEM (Security Information and Event Management) tool that detects **SSH brute-force attacks** from Linux logs and visualizes them on a live web dashboard.

## Screenshots

### v2 (auto-refresh, hourly chart, severity levels)
![Dashboard v2](dashboard.png)

### v1 (basic brute-force detection)
![Dashboard v1](dashboard-v1.png)

## Features
- Parses SSH failed-login events from system logs (`journalctl`)
- Stores events in SQLite
- Flags brute-force attempts (5+ failed logins from one IP)
- **Auto-refresh** every 10 seconds
- **Failed logins per hour** line chart
- **Severity levels**: 🟡 Medium (5+ fails), 🔴 High (10+ fails)
- **`--watch` mode** for the parser (re-parses logs every 10 seconds)
- Charts for top attacker IPs and targeted usernames

## Tech Stack
Python, Flask, SQLite, Chart.js, Regex

## How to Run
```bash
sudo apt install python3-flask openssh-server -y
sudo systemctl start ssh

# generate fake failed logins (enter wrong passwords)
ssh fakeuser@localhost
```

Terminal 1 (parser, keeps updating the database):
```bash
sudo python3 parser.py --watch
```

Terminal 2 (dashboard):
```bash
python3 app.py
```

Open http://127.0.0.1:5000

## Tested On
Kali Linux (VirtualBox VM) with simulated attacks

## Changelog
- **v2**: auto-refresh, hourly chart, severity levels, parser watch mode
- **v1**: log parser, brute-force detection, basic dashboard

## Future Improvements
- Real attack test with two VMs (Kali attacker + Ubuntu victim, Hydra)
- IP geolocation map
- Email / Telegram alerts
- More detections (successful login after many fails, new user created, sudo misuse)
- Windows event log support

## Author
Bhuvaneshwaran S (Bumblebee) | B.E. CSE (Cyber Security)
