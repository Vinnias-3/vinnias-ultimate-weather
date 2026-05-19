#!/bin/bash
# Uninstall script for Vinnias Weather Web App
# Developed by Vinnias Mbuthia ⚡

echo "⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡"
echo "⚡                              ⚡"
echo "⚡  VINNIAS WEATHER UNINSTALLER ⚡"
echo "⚡        WITH HORNS POWER      ⚡"
echo "⚡                              ⚡"
echo "⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡"

echo -e "\n🗑️  Removing Vinnias Weather App...\n"

# Remove application directory
sudo rm -rf /opt/vinnias-weather

# Remove desktop entry
sudo rm -f /usr/share/applications/vinnias-weather.desktop

echo -e "\n✅ Uninstall Complete!"
echo "⚡ Weather App removed from your system"
echo -e "\n🔧 Thank you for using Vinnias Apps!\n"
