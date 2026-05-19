#!/usr/bin/env python3
"""
Weather Forecasting App
Developed by Vinnias Mbuthia 🦁
Symbol: V with horns ⚡
"""

import os
import json
import requests
from datetime import datetime
import sys

# Clear screen function
def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

# Vinnias logo with horns
def show_logo():
    print("""    
    ⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️
    ⚔️                                    ⚔️
    ⚔️     ╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱     ⚔️
    ⚔️       ╲╱    VINNIAS MBUTHIA    ╲╱     ⚔️
    ⚔️        ╱╲     WEATHER APP      ╱╲     ⚔️
    ⚔️     ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱     ⚔️
    ⚔️           ⚡ HORNS OF POWER ⚡         ⚔️
    ⚔️                                    ⚔️
    ⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️⚔️
    """)

# Get weather function
def get_weather(city):
    try:
        # Using wttr.in service (no API key needed)
        url = f"https://wttr.in/{city}?format=%c+%t+%w+%h+%p"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.text.strip()
        else:
            return "City not found"
    except:
        return "Error fetching weather"

# Main function
def main():
    clear_screen()
    show_logo()
    
    print("\n" + "="*50)
    print("🌍 ENTER CITY NAME (or 'q' to quit)")
    print("="*50)
    
    while True:
        print("\n" + "─"*40)
        city = input("🏙️ City: ").strip()
        
        if city.lower() == 'q':
            print("\n👋 Thank you for using Vinnias Weather App!")
            print("⚡ Stay powerful!\n")
            break
        
        if city:
            print("\n🔍 Fetching weather for", city, "...")
            weather = get_weather(city)
            
            print("\n" + "📊"*25)
            print(f"📍 {city.upper()}")
            print("📊"*25)
            print(f"\n{weather}\n")
            print("📊"*25)
            
            # Parse and show additional info
            try:
                detailed = requests.get(f"https://wttr.in/{city}?format=%l:+%c+%t+feels+like+%f+Humidity+%h+Wind+%w", timeout=10)
                if detailed.status_code == 200:
                    print(f"\n📈 Details: {detailed.text.strip()}")
            except:
                pass
            
            print("\n" + "─"*40)
            input("Press ENTER to check another city...")
            clear_screen()
            show_logo()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Weather App closed. Stay dry, Vinnias! ⚡\n")
        sys.exit(0)
