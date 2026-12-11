import os
import json
import urllib.request

USER_ID = "1904110"
URL = f"https://labs.hackthebox.com/api/v4/user/profile/basic/{USER_ID}"

TOKEN = os.environ.get("HTB_TOKEN")
if not TOKEN:
    raise SystemExit("HTB_TOKEN belum diset di environment/GitHub Secrets")

req = urllib.request.Request(
    URL,
    headers={
        "User-Agent": "Mozilla/5.0",
        "Authorization": f"Bearer {TOKEN}",
    },
)

with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())["profile"]

name = data.get("name", "Hacker")
rank = data.get("rank", "Noob")
points = data.get("points", 0)
user_owns = data.get("user_owns", 0)
system_owns = data.get("system_owns", 0)
ranking = data.get("ranking", "N/A")

svg_content = f"""<svg width="420" height="150" viewBox="0 0 420 150" xmlns="http://www.w3.org/2000/svg">
  <rect width="420" height="150" rx="10" fill="#141d2b" stroke="#9fef00" stroke-width="2"/>
  <text x="20" y="35" fill="#9fef00" font-family="monospace" font-size="18" font-weight="bold">HTB // {name}</text>
  <text x="20" y="65" fill="#ffffff" font-family="monospace" font-size="14">Rank        : {rank} (#{ranking})</text>
  <text x="20" y="90" fill="#ffffff" font-family="monospace" font-size="14">Points      : {points}</text>
  <text x="20" y="115" fill="#a4b1cd" font-family="monospace" font-size="14">System Owns : {system_owns}  |  User Owns : {user_owns}</text>
</svg>"""

with open("htb-stats.svg", "w") as f:
    f.write(svg_content)
