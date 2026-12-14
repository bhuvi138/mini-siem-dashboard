import os, sqlite3
from flask import Flask, jsonify

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "siem.db")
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
    .high { color: #f87171; font-weight: bold; }
    .medium { color: #fbbf24; font-weight: bold; }
    small { color: #94a3b8; }
  </style>
</head>
<body>
  <h1>🛡️ Mini SIEM Dashboard</h1>
  <small id="updated"></small>
  <div class="card"><h3>Alerts</h3><div id="alerts"></div></div>
  <div class="card"><h3>Failed Logins per Hour</h3><canvas id="timeChart"></canvas></div>
  <div class="card"><h3>Top Attacker IPs</h3><canvas id="ipChart"></canvas></div>
  <div class="card"><h3>Targeted Usernames</h3><canvas id="userChart"></canvas></div>
  <script>
    const mk = (id, type, label) => new Chart(document.getElementById(id), {
      type: type, data: { labels: [], datasets: [{ label: label, data: [] }] }
    });
    const ipC = mk('ipChart', 'bar', 'Failed logins');
    const userC = mk('userChart', 'bar', 'Attempts');
    const timeC = mk('timeChart', 'line', 'Failed logins');

    function setChart(c, rows) {
      c.data.labels = rows.map(x => x[0]);
      c.data.datasets[0].data = rows.map(x => x[1]);
      c.update();
    }

    async function load() {
      const d = await (await fetch('/data')).json();
      setChart(ipC, d.ips);
      setChart(userC, d.users);
      setChart(timeC, d.hours);
      document.getElementById('alerts').innerHTML = d.ips
        .filter(x => x[1] >= 5)
        .map(x => x[1] >= 10
          ? '<p class="high">🔴 HIGH: brute force from ' + x[0] + ' (' + x[1] + ' fails)</p>'
          : '<p class="medium">🟡 MEDIUM: brute force from ' + x[0] + ' (' + x[1] + ' fails)</p>')
        .join('') || 'No alerts';
      document.getElementById('updated').textContent =
        'Last updated: ' + new Date().toLocaleTimeString();
    }
    load();
    setInterval(load, 10000);   // auto-refresh every 10 sec
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return PAGE

@app.route("/data")
def data():
    db = sqlite3.connect(DB)
    ips = db.execute("SELECT ip, COUNT(*) FROM fails GROUP BY ip ORDER BY 2 DESC LIMIT 10").fetchall()
    users = db.execute("SELECT user, COUNT(*) FROM fails GROUP BY user ORDER BY 2 DESC LIMIT 10").fetchall()
    hours = db.execute("SELECT substr(time,1,13) || ':00', COUNT(*) FROM fails GROUP BY 1 ORDER BY 1").fetchall()
    db.close()
    return jsonify(ips=ips, users=users, hours=hours)

app.run(debug=True)
