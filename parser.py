import re, sqlite3, subprocess

pattern = re.compile(
    r"^(\w{3}\s+\d+\s[\d:]+).*Failed password for (?:invalid user )?(\S+) from (\S+)"
)

logs = subprocess.run(
    ["journalctl", "--no-pager"], capture_output=True, text=True
).stdout

db = sqlite3.connect("siem.db")
db.execute("CREATE TABLE IF NOT EXISTS fails(time TEXT, user TEXT, ip TEXT)")
db.execute("DELETE FROM fails")  # duplicate varaama irukka

for line in logs.splitlines():
    m = pattern.search(line)
    if m:
        db.execute("INSERT INTO fails VALUES (?,?,?)", m.groups())
db.commit()

top = db.execute(
    "SELECT ip, COUNT(*) c FROM fails GROUP BY ip ORDER BY c DESC LIMIT 5"
)
for ip, c in top:
    print(ip, c, "🚨 BRUTE FORCE" if c >= 5 else "")
