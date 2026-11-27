#!/usr/bin/env bash
# GitHub'daki son hali çeker ve siteyi yayına kopyalar.
# Kullanım (laptopta, deponun içinde):  ./deploy/yayinla.sh
set -euo pipefail
cd "$(dirname "$0")/.."
git pull --ff-only
# İstersen siteyi yeniden derle (python3 varsa); yoksa depodaki hazır site/ kullanılır
if command -v python3 >/dev/null; then python3 build.py; fi
sudo mkdir -p /var/www/zaferix
sudo rsync -a --delete site/ /var/www/zaferix/
sudo systemctl reload caddy 2>/dev/null || true
echo "Yayında: /var/www/zaferix"
