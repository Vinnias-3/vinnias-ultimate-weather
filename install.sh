#!/bin/bash
echo "⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️"
echo "⚡                              ⚡"
echo "⚡   VINNIAS ULTIMATE WEATHER   ⚡"
echo "⚡        THE HORNED ONE        ⚡"
echo "⚡                              ⚡"
echo "⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️⚡⚔️"

sudo mkdir -p /opt/vinnias-ultimate-weather
sudo cp index.html /opt/vinnias-ultimate-weather/

sudo tee /usr/share/applications/vinnias-ultimate.desktop > /dev/null <<EOF
[Desktop Entry]
Name=Vinnias Ultimate Weather ⚡
Comment=Complete Weather Solution by Vinnias Mbuthia
Exec=xdg-open /opt/vinnias-ultimate-weather/index.html
Icon=/opt/vinnias-ultimate-weather/icon
Terminal=false
Type=Application
Categories=Utility;Weather;
EOF

echo "✅ INSTALL COMPLETE!"
echo "⚡ Find 'Vinnias Ultimate Weather' in your apps"
