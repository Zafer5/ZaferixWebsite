#!/usr/bin/env bash
# Laptopta İLK KURULUM (Debian/Ubuntu tabanlı Linux). Bir kez çalıştır:
#   git clone https://github.com/Zafer5/ZaferixWebsite.git ~/zaferix && cd ~/zaferix && ./deploy/kurulum.sh
set -euo pipefail
cd "$(dirname "$0")/.."
sudo apt-get update
sudo apt-get install -y rsync python3 debian-keyring debian-archive-keyring apt-transport-https curl gpg
# Caddy (resmi depo)
if ! command -v caddy >/dev/null; then
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
  sudo apt-get update && sudo apt-get install -y caddy
fi
sudo cp deploy/Caddyfile /etc/caddy/Caddyfile
./deploy/yayinla.sh
sudo systemctl enable --now caddy
sudo systemctl reload caddy
# Kapak kapanınca / boşta uyumasın
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
sudo sed -i 's/^#\?HandleLidSwitch=.*/HandleLidSwitch=ignore/; s/^#\?HandleLidSwitchExternalPower=.*/HandleLidSwitchExternalPower=ignore/' /etc/systemd/logind.conf
sudo systemctl restart systemd-logind || true
echo
echo "Kurulum bitti. Site laptopta http://localhost:8080 adresinde çalışıyor."
echo "Dışarıya açmak için: deploy/cloudflared-config.yml ve README'deki Cloudflare Tunnel adımları."
