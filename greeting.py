import re
from datetime import datetime
from urllib.parse import quote_plus
from zoneinfo import ZoneInfo

TZ = "UTC"  # change to your timezone, e.g. "Europe/Berlin"
hour = datetime.now(ZoneInfo(TZ)).hour

if 5 <= hour < 12:
    icon, msg = "🌅", "Good morning"
elif 12 <= hour < 17:
    icon, msg = "☀️", "Good afternoon"
elif 17 <= hour < 21:
    icon, msg = "🌆", "Good evening"
else:
    icon, msg = "🌙", "Hey, night owl"

lines = quote_plus(f"{msg} and welcome!;Researcher | 5G & 6G | Telecom;Exploring DataOps & K8s")
svg = (
    "https://readme-typing-svg.demolab.com"
    f"?font=Fira+Code&size=22&pause=1000&color=36BCF7&center=true&vCenter=true&width=550&lines={lines}"
)

block = f"""<!--GREETING:START-->
<h1 align="center">{icon} {msg}! {icon}</h1>
<p align="center"><img src="{svg}" alt="Typing animation" /></p>
<!--GREETING:END-->"""

with open("README.md", encoding="utf-8") as f:
    text = f.read()

text = re.sub(r"<!--GREETING:START-->.*?<!--GREETING:END-->", block, text, flags=re.S)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)
