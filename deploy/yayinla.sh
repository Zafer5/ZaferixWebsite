#!/usr/bin/env bash
# Siteyi derleyip /var/www/site klasörüne kopyalar. Kullanım: ./deploy/yayinla.sh
set -euo pipefail
cd "$(dirname "$0")/.."
python3 build.py
sudo mkdir -p /var/www/site
sudo rsync -a --delete dist/ /var/www/site/
echo "Yayınlandı: /var/www/site"
