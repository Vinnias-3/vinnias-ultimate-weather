# Vinnias Ultimate Weather ⚡

Weather forecasting app by **Vinnius Mbuthia** — available in both **CLI (terminal)** and **Web (browser)** versions. No API key required.

## Features
- **CLI Version** — Lightweight terminal-based weather lookup using wttr.in
- **Web Version** — Beautiful animated HTML dashboard with full weather display
- **No API key needed** — Uses free wttr.in service
- **Custom Vinnias branding** — Horned logo, unique ASCII art
- **Desktop integration** — Appears in Applications menu under Utilities
- **One-command install & uninstall**

## Requirements
- Python 3.6+ (for CLI version)
- Any modern web browser (for Web version)
- Linux-based OS (Parrot OS, Kali, Ubuntu, Debian, Mint)
- Internet connection

## Quick Install

### Option 1: One-Command Install (Web Version)
```bash
git clone https://github.com/Vinnias-3/vinnias-ultimate-weather.git
cd vinnias-ultimate-weather
chmod +x install.sh
./install.sh
Option 2: Manual Install
bash
# Clone the repo
git clone https://github.com/Vinnias-3/vinnias-ultimate-weather.git
cd vinnias-ultimate-weather

# For Web version — open in browser
xdg-open index.html

# For CLI version — run Python script
python3 weather.py
What the Installer Does
Creates /opt/vinnias-ultimate-weather/ directory

Copies the web dashboard to the system

Creates a desktop entry so the app appears in Applications → Utilities

The app opens in your default browser

How to Run
Web Dashboard
After installation, find Vinnias Ultimate Weather ⚡ in your Applications menu.
Or manually:

bash
xdg-open /opt/vinnias-ultimate-weather/index.html
CLI Version
bash
python3 weather.py
Enter any city name and get instant weather data.

Uninstall
bash
chmod +x uninstall.sh
./uninstall.sh
This removes the application directory and desktop entry.

Project Structure
text
vinnias-ultimate-weather/
├── weather.py       # CLI weather app (Python)
├── index.html       # Web dashboard (HTML/CSS/JS)
├── install.sh       # Automated installer
└── uninstall.sh     # Clean removal script
Tech Stack
Python 3 — CLI application

HTML/CSS/JS — Web dashboard with animated gradient background

wttr.in API — Free weather data, no key required

Screenshot
The web dashboard features:

Animated gradient background

City search input

Temperature, humidity, wind, and pressure display

Custom Vinnias horns logo

Author
Vinnius Mbuthia

GitHub: Vinnias-3

Portfolio: vinnius-portfolio-4bcd.vercel.app

Email: techglobal824@gmail.com

License
MIT — Free to use, modify, and distribute.
