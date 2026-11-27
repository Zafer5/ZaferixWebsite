# Zaferix — web sitesi

Zaferix'in oyun ve uygulama sitesi. Türkçe + İngilizce, statik (sunucu tarafı kod yok).

```
site/        → YAYINLANAN SİTE (hazır HTML/CSS/görseller). Sunucu bu klasörü gösterir.
build.py     → Tüm içerik burada (uygulamalar, metinler, linkler). Değiştir → python3 build.py → site/ yenilenir.
assets/      → Stil, logo, uygulama simgeleri ve ekran görüntüleri (kaynak)
marka/       → Logo dosyaları (SVG, PNG)
deploy/      → Laptop kurulumu: kurulum.sh, yayinla.sh, Caddyfile, Cloudflare Tunnel ayarı
tools/       → Paylaşım görseli ve simge üretici
```

## Laptopta yayın (Linux)

**İlk kurulum (bir kez):**
```bash
git clone https://github.com/Zafer5/ZaferixWebsite.git ~/zaferix
cd ~/zaferix
./deploy/kurulum.sh
```
Bu; Caddy'yi kurar, siteyi `/var/www/zaferix` klasörüne koyar, laptopun kapak kapanınca uyumasını kapatır.
Site laptopta `http://localhost:8080` adresinde çalışır.

**Dışarıya açmak (Cloudflare Tunnel, modemde port açmadan):**
```bash
# cloudflared kur: https://pkg.cloudflare.com/
cloudflared tunnel login
cloudflared tunnel create zaferix-site
cloudflared tunnel route dns zaferix-site zaferix.com
cloudflared tunnel route dns zaferix-site www.zaferix.com
cp deploy/cloudflared-config.yml ~/.cloudflared/config.yml   # içindeki KULLANICI ve TUNNEL-ID'yi düzenle
sudo cloudflared service install
```

**Güncelleme (her değişiklikten sonra):** GitHub'a gönder, laptopta:
```bash
cd ~/zaferix && ./deploy/yayinla.sh
```

## İçerik düzenleme
`build.py` dosyasının başı:
- `SITE` → alan adı (`url`), e-posta, sosyal hesaplar
- `APPS` → her oyun/uygulama: açıklama, özellikler, SSS, gizlilik ayarları, Google Play linki
- `"kind": "game"` / `"app"` → hangi bölümde görüneceği
- Windows sürümü: `"desktop": {"windows": {"url": "İNDİRME-LİNKİ", "version": "1.0.0", "size": "85 MB"}}`
- Ekran görüntüleri: `assets/shots/<slug>-1.webp`, `-2.webp` … otomatik eklenir
- Simge: `assets/icons/<slug>.png`

Sonra `python3 build.py` → `site/` güncellenir.

## Google Play Console'a eklenecek linkler (alan adı zaferix.com ise)
- Gizlilik politikası: `https://zaferix.com/gizlilik/<slug>.html`
- Açık Kasa hesap silme: `https://zaferix.com/gizlilik/acik-kasa.html#hesap-silme`
- Web sitesi: `https://zaferix.com/uygulamalar/<slug>.html`

Search Console'a `https://zaferix.com/sitemap.xml` gönder.
