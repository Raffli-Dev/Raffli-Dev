import urllib.request
import json

USER_ID = "1904110"
HOST = "https://hackthebox.com"
PATH = f"/api/v4/profile/basic/{USER_ID}"
URL = f"https://{HOST}{PATH}"

req = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())['profile']

name = data.get('name', 'Hacker')
rank = data.get('rank', 'Noob')
points = data.get('points', 0)
user_owns = data.get('user_owns', 0)
system_owns = data.get('system_owns', 0)
ranking = data.get('ranking', 'N/A')

svg_ns = "http://w3.org"
svg_content = f"""<svg width="420" height="150" viewBox="0 0 420 150" xmlns="{svg_ns}">
  <rect width="420" height="150" rx="10" fill="#141d2b" stroke="#9fef00" stroke-width="2"/>
  <text x="20" y="35" fill="#9fef00" font-family="monospace" font-size="18" font-weight="bold">HTB // {name}</text>
  <text x="20" y="65" fill="#ffffff" font-family="monospace" font-size="14">Rank        : {rank} (#{ranking})</text>
  <text x="20" y="90" fill="#ffffff" font-family="monospace" font-size="14">Points      : {points}</text>
  <text x="20" y="115" fill="#a4b1cd" font-family="monospace" font-size="14">System Owns : {system_owns}  |  User Owns : {user_owns}</text>
</svg>"""

with open("htb-stats.svg", "w") as f:
    f.write(svg_content)
