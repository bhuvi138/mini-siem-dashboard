import sqlite3
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>Mini SIEM</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    body { font-family: sans-serif; background: #0f172a; color: #e2e8f0; padding: 20px; }
    .card { background: #1e293b; padding: 16px; border-radius: 12px; margin-bottom: 20px; max-width: 700px; }
    .alert { color: #f87171; font-weight: bold; }
  </style>
</head>
<body>
  <h1>🛡️ Mini SIEM Dashboard</h1>
  <div class="card"><h3>Top Attacker IPs</h3><canvas id="ipChart"></canvas></div>
  <div class="card"><h3>Targeted Usernames</h3><canvas id="userChart"></canvas></div>
  <div class="card"><h3>Alerts</h3><div id="alerts"></div></div>
  <script>
    fetch('/data').then(r => r.json()).then(d => {
      new Chart(document.getElementById('ipChart'), {
        type: 'bar',
        data: { labels: d.ips.map(x => x[0]), datasets: [{ label: 'Failed logins', data: d.ips.map(x => x[1]) }] }
      });
      new Chart(document.getElementById('userChart'), {
        type: 'bar',
        data: { labels: d.users.map(x => x[0]), datasets: [{ label: 'Attempts', data: d.users.map(x => x[1]) }] }
      });
      document.getElementById('alerts').innerHTML = d.ips
        .filter(x => x[1] >= 5)
        .map(x => '<p class="alert">🚨 Brute force from ' + x[0] + ' (' + x[1] + ' fails)</p>')
        .join('') || 'No alerts';
    });
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/data")
def data():
    db = sqlite3.connect("siem.db")
    ips = db.execute("SELECT ip, COUNT(*) FROM fails GROUP BY ip ORDER BY 2 DESC LIMIT 10").fetchall()
    users = db.execute("SELECT user, COUNT(*) FROM fails GROUP BY user ORDER BY 2 DESC LIMIT 10").fetchall()
    return jsonify(ips=ips, users=users)

app.run(debug=True)
