# Zaferix sitesi

## Düzenleme
Tüm içerik `build.py` dosyasının başında:
- `SITE` → alan adı (`url`), e-posta, sosyal hesaplar, `open_for_work` (Hizmetler bölümü)
- `APPS` → uygulamalar: açıklama, özellikler, SSS, gizlilik ayarları, ekran görüntüleri

Yeni oyun/uygulama eklemek için `APPS` listesine bir blok kopyala.
`"kind": "game"` → Oyunlarım bölümüne, `"kind": "app"` → Uygulamalarım bölümüne düşer.

### Masaüstü (Windows) sürüm eklemek
Ürünün bloğuna (Açık Kasa'da hazır duruyor):
```
"desktop": {"windows": {"url": "İNDİRME-LİNKİ", "version": "1.0.0", "size": "85 MB", "note": {...}}},
```
`url` boşsa "Windows · Yakında" görünür; doluysa mavi "Windows için indir" butonu
hem ana sayfada, hem uygulama sayfasında, hem de İndirme merkezinde (indir.html) çıkar.
Link olarak Microsoft Store sayfası ya da GitHub Releases dosya linki önerilir.
Simge: `assets/icons/<slug>.png` koyarsan o kullanılır (512x512 önerilir).
Ekran görüntüsü: `assets/shots/` içine koy, `"shots": ["assets/shots/acik-kasa-1.png", ...]` yaz.

Sonra:  `python3 build.py`  → çıktı `dist/` klasöründe.

## Laptopta yayın (Linux)
1. Caddy kur: https://caddyserver.com/docs/install
2. `sudo cp deploy/Caddyfile /etc/caddy/Caddyfile && sudo systemctl enable --now caddy`
3. `./deploy/yayinla.sh`   (her güncellemede tekrar çalıştır)
4. Cloudflare Tunnel:
   ```
   cloudflared tunnel login
   cloudflared tunnel create zaferix-site
   cloudflared tunnel route dns zaferix-site zaferix.com
   cloudflared tunnel route dns zaferix-site www.zaferix.com
   cp deploy/cloudflared-config.yml ~/.cloudflared/config.yml   # içini düzenle
   sudo cloudflared service install
   ```
5. Kapak kapanınca uyumasın:
   `sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target`
   `/etc/systemd/logind.conf` → `HandleLidSwitch=ignore`, sonra `sudo systemctl restart systemd-logind`

## Google Play'e eklenecek linkler (alan adı zaferix.com ise)
- Gizlilik politikası: https://zaferix.com/gizlilik/<slug>.html
- Açık Kasa hesap silme: https://zaferix.com/gizlilik/acik-kasa.html#hesap-silme
- Web sitesi: https://zaferix.com/uygulamalar/<slug>.html

## Google Search Console
Siteyi ekle ve `https://zaferix.com/sitemap.xml` adresini gönder.
