import os, re, sqlite3, subprocess, sys, time

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "siem.db")
pattern = re.compile(
    r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d).*Failed password for (?:invalid user )?(\S+) from (\S+)"
)

def run():
    logs = subprocess.run(
        ["journalctl", "--no-pager", "-o", "short-iso"],
        capture_output=True, text=True
    ).stdout
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS fails(time TEXT, user TEXT, ip TEXT)")
    db.execute("DELETE FROM fails")  # duplicate varaadhu
    for line in logs.splitlines():
        m = pattern.search(line)
        if m:
            db.execute("INSERT INTO fails VALUES (?,?,?)", m.groups())
    db.commit()
    for ip, c in db.execute(
        "SELECT ip, COUNT(*) FROM fails GROUP BY ip ORDER BY 2 DESC LIMIT 5"
    ):
        tag = "🔴 HIGH" if c >= 10 else "🟡 MEDIUM" if c >= 5 else ""
        print(ip, c, tag)
    db.close()

if __name__ == "__main__":
    if "--watch" in sys.argv:      # every 10 sec auto run
        while True:
            run()
            print("---")
            time.sleep(10)
    else:
        run()
