import os
import json
import urllib.request
import base64

USER_ID = "1904110"
TOKEN = os.environ.get("HTB_TOKEN")
BASE_URL = "https://labs.hackthebox.com/api/v4"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Authorization": f"Bearer {TOKEN}"
}

def fetch_api(path):
    req = urllib.request.Request(f"{BASE_URL}{path}", headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        print(f"[Warning] Gagal mengambil {path}: {e}")
        return {}

# --- PENGAMBILAN DATA HTB ---
basic_res = fetch_api(f"/user/profile/basic/{USER_ID}")
profile = basic_res.get("profile", {})

summary_res = fetch_api(f"/user/profile/summary")
user_info = fetch_api("/user/info").get("info", {})
sherlock_res = fetch_api(f"/user/profile/progress/sherlocks/{USER_ID}")

# Nilai Default
name = profile.get("name", "raffli")
rank = profile.get("rank", "Master")
points = profile.get("points") or user_info.get("points", 390)
level = user_info.get("level") or 61
xp_current = user_info.get("current_xp") or 1424
xp_next = user_info.get("next_level_xp") or 1852

xp_percent = min((xp_current / xp_next) * 100, 100) if xp_next > 0 else 0
xp_bar_width = (xp_percent / 100) * 200

machines_owned = profile.get("user_owns", 0) + profile.get("system_owns", 0)
sherlocks_owned = sherlock_res.get("owned", 2) if isinstance(sherlock_res, dict) else 2

# --- DOWNLOAD LOGO & ENCODE KE BASE64 ---
# Menggunakan Apple Touch Icon dari HTML yang kamu berikan
logo_url = "https://app.hackthebox.com/images/HTB-favicon/apple-touch-icon.png"
logo_src = ""
try:
    logo_req = urllib.request.Request(logo_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(logo_req, timeout=10) as response:
        logo_data = response.read()
        logo_base64 = base64.b64encode(logo_data).decode('utf-8')
        logo_src = f"data:image/png;base64,{logo_base64}"
except Exception as e:
    print(f"Gagal mengunduh logo: {e}")
    # Jika gagal, logo dibiarkan kosong, tapi SVG tetap dibuat
    logo_src = ""

# --- PEMBUATAN SVG ---
svg_ns = "http://www.w3.org/2000/svg"

svg = f'''<svg width="850" height="320" viewBox="0 0 850 320" xmlns="{svg_ns}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b101e" />
      <stop offset="100%" stop-color="#131a26" />
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1a2332" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#141b26" stop-opacity="0.9" />
    </linearGradient>
    <linearGradient id="greenGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9fef00" />
      <stop offset="100%" stop-color="#78b800" />
    </linearGradient>
    <linearGradient id="purpleGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#c084fc" />
      <stop offset="100%" stop-color="#7e22ce" />
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#2d3b52" stroke-width="1" opacity="0.3"/>
    </pattern>
  </defs>

  <rect width="850" height="320" rx="16" fill="url(#bgGrad)" />
  <rect width="850" height="320" rx="16" fill="url(#grid)" />
  <rect width="850" height="320" rx="16" fill="none" stroke="#2d3b52" stroke-width="2" />

  <!-- Logo HTB (Base64) -->
  <image href="{logo_src}" x="680" y="25" width="40" height="40" preserveAspectRatio="xMaxYMid meet" />

  <circle cx="45" cy="45" r="22" fill="#1a2332" stroke="#9fef00" stroke-width="2" />
  <circle cx="45" cy="45" r="18" fill="url(#greenGrad)" opacity="0.2" />
  <text x="45" y="51" fill="#9fef00" font-family="monospace" font-size="18" font-weight="bold" text-anchor="middle">{name[0].upper()}</text>
  
  <text x="85" y="42" fill="#ffffff" font-family="'Segoe UI', Ubuntu, sans-serif" font-size="22" font-weight="bold">{name} <tspan fill="#8b949e" font-size="16" font-weight="normal">#ID</tspan></text>
  <rect x="85" y="52" width="70" height="20" rx="4" fill="#2d3b52" />
  <text x="120" y="66" fill="#9fef00" font-family="monospace" font-size="11" font-weight="bold" text-anchor="middle">HACKER</text>

  <!-- KARTU 1 -->
  <rect x="20" y="100" width="260" height="200" rx="12" fill="url(#cardGrad)" stroke="#2d3b52" />
  <text x="40" y="135" fill="#8b949e" font-family="monospace" font-size="13">LEVEL</text>
  <text x="40" y="175" fill="#ffffff" font-family="monospace" font-size="36" font-weight="bold">{level}</text>
  <rect x="40" y="195" width="220" height="10" rx="5" fill="#2d3b52" />
  <rect x="40" y="195" width="{xp_bar_width}" height="10" rx="5" fill="url(#greenGrad)" filter="url(#glow)" />
  <text x="260" y="188" fill="#8b949e" font-family="monospace" font-size="12" text-anchor="end">{xp_current}/{xp_next}</text>
  <rect x="40" y="220" width="220" height="60" rx="8" fill="#111927" stroke="#2d3b52" />
  <text x="55" y="245" fill="#ffffff" font-family="'Segoe UI', Ubuntu, sans-serif" font-size="16" font-weight="bold">{rank}</text>
  <text x="55" y="265" fill="#8b949e" font-family="monospace" font-size="11">HTB Rank</text>
  <text x="230" y="255" fill="#9fef00" font-family="monospace" font-size="14" text-anchor="end">◇◇◇</text>

  <!-- KARTU 2 -->
  <rect x="295" y="100" width="260" height="200" rx="12" fill="url(#cardGrad)" stroke="#2d3b52" />
  <polygon points="425,125 450,139 450,167 425,181 400,167 400,139" fill="#111927" stroke="url(#purpleGrad)" stroke-width="3" filter="url(#glow)"/>
  <text x="425" y="157" fill="#ffffff" font-family="monospace" font-size="18" font-weight="bold" text-anchor="middle">S12</text>
  <text x="425" y="200" fill="#a855f7" font-family="monospace" font-size="12" font-weight="bold" text-anchor="middle">PLATINUM TIER</text>
  <text x="425" y="230" fill="#ffffff" font-family="monospace" font-size="24" font-weight="bold" text-anchor="middle">#1443</text>
  <text x="315" y="245" fill="#8b949e" font-family="monospace" font-size="12">POINTS</text>
  <text x="315" y="270" fill="#9fef00" font-family="monospace" font-size="20" font-weight="bold">{points}</text>
  <text x="535" y="245" fill="#8b949e" font-family="monospace" font-size="12" text-anchor="end">FLAGS</text>
  <text x="535" y="270" fill="#ffffff" font-family="monospace" font-size="20" font-weight="bold" text-anchor="end">12/18</text>

  <!-- KARTU 3 -->
  <rect x="570" y="100" width="260" height="200" rx="12" fill="url(#cardGrad)" stroke="#2d3b52" />
  <text x="590" y="135" fill="#8b949e" font-family="monospace" font-size="12">MACHINES</text>
  <text x="590" y="165" fill="#ffffff" font-family="monospace" font-size="22" font-weight="bold">{machines_owned}<tspan fill="#8b949e" font-size="14" font-weight="normal">/565</tspan></text>
  <line x1="590" y1="180" x2="810" y2="180" stroke="#2d3b52" stroke-width="1" />
  <text x="590" y="205" fill="#8b949e" font-family="monospace" font-size="12">SHERLOCKS</text>
  <text x="590" y="235" fill="#ffffff" font-family="monospace" font-size="22" font-weight="bold">{sherlocks_owned}<tspan fill="#8b949e" font-size="14" font-weight="normal">/333</tspan></text>
  <line x1="590" y1="250" x2="810" y2="250" stroke="#2d3b52" stroke-width="1" />
  <text x="590" y="275" fill="#8b949e" font-family="monospace" font-size="12">CHALLENGES</text>
  <text x="590" y="295" fill="#ffffff" font-family="monospace" font-size="22" font-weight="bold">9<tspan fill="#8b949e" font-size="14" font-weight="normal">/867</tspan></text>
</svg>'''

with open("htb-stats.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("htb-stats.svg berhasil dibuat dengan logo Base64.")
