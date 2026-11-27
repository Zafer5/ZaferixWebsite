#!/usr/bin/env python3
"""
Zaferix site generator.
Edit SITE / APPS below, then run:  python3 build.py
Output goes to ./site  (bu klasör yayınlanan sitedir)
"""
import html, json, os, shutil, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "site")

# ---------------------------------------------------------------- SETTINGS
SITE = {
    "url": "https://zaferix.com",          # <-- alan adını alınca değiştir
    "brand": "Zaferix",
    "owner": "Zafer",
    "city": {"tr": "İstanbul", "en": "Istanbul, Türkiye"},
    "email": "zaferix.destek@gmail.com",
    "play_dev": "https://play.google.com/store/apps/developer?id=Zaferix",
    # Boş bırakılan sosyal hesaplar sitede görünmez
    "socials": {"LinkedIn": "", "GitHub": "", "X": "", "Instagram": ""},
    "open_for_work": False,                 # True yaparsan "Hizmetler" bölümü görünür
    "updated": "2026-11-26",
}

# ---------------------------------------------------------------- APPS
# icon: assets/icons/<slug>.png varsa o kullanılır, yoksa icon_url.
APPS = [
    {
        "slug": "altin-vakit",
        "who": {"tr": 'Namaz vakitlerini takip etmek, ezanı kaçırmamak ve ibadetlerini düzenli kaydetmek isteyen herkes için. İnternet olmadan da çalıştığı için yolda ve köyde de güvenle kullanılır.', "en": 'For anyone who wants to follow prayer times, never miss the adhan and keep a steady record of their prayers. It works offline, so it can be trusted on the road and in rural areas too.'},
        "kind": "app",
        "name": "Altın Vakit",
        "full": {"tr": "Altın Vakit: Namaz Vakitleri", "en": "Altın Vakit: Prayer Times"},
        "status": "live",
        "play": "https://play.google.com/store/apps/details?id=com.antigravity.namaz.namaz_vakti",
        "icon_url": "https://play-lh.googleusercontent.com/r5uN0NmJnGJYUknrHAwiaGqSEkgiwQQZMMM41y1_txypGyALwZWmx_8uleKZ85WMRkRLv5jK64FF7G0NpxUm=w240-h480",
        "colors": ("#1d8a64", "#06342a"),
        "category": {"tr": "Yaşam tarzı", "en": "Lifestyle"},
        "ld_category": "LifestyleApplication",
        "rating": "3+",
        "short": {
            "tr": "Türkiye'nin 973 ilçesi için internetsiz namaz vakitleri, ezan, kıble ve ibadet takibi.",
            "en": "Offline prayer times for all 973 districts of Türkiye, with adhan, qibla and prayer tracking.",
        },
        "long": {
            "tr": "Altın Vakit, namaz vakitlerini internete ihtiyaç duymadan doğrudan telefonunda hesaplar. Sade arayüzü ve büyük yazılarıyla her yaştan kullanıcı için tasarlandı. Ezan, sahur alarmı, kıble pusulası ve ibadet takibi tek uygulamada.",
            "en": "Altın Vakit calculates prayer times right on your phone, with no internet connection needed. Its simple interface and large text are designed for users of every age. Adhan, suhoor alarm, qibla compass and prayer tracking in one app.",
        },
        "features": {
            "tr": ["973 ilçe için otomatik ya da elle seçilen, internetsiz vakit hesaplama",
                   "Vakit girince ezan; kısa ezan ve kendi kaydın seçenekleri",
                   "Kapatılana kadar çalan sabah ve sahur alarmı",
                   "Namaz takibi, seriler ve rozetler; kaza namazı hesaplayıcı",
                   "Kıble pusulası ve yakındaki camiler",
                   "Kur'an, sureler, Esmaü'l-Hüsna, zikirmatik ve namaz rehberi",
                   "Hicri takvim, dini günler, imsakiye ve zekât hesaplayıcı",
                   "Veriler yalnızca telefonda; yedekleme ve aktarma seçenekleri"],
            "en": ["Offline prayer times for 973 districts, detected automatically or chosen manually",
                   "Adhan at prayer time, with short adhan and custom recording options",
                   "Morning and suhoor alarm that rings until you dismiss it",
                   "Prayer tracking with streaks and badges; missed-prayer calculator",
                   "Qibla compass and nearby mosques",
                   "Quran, surahs, Asma'ul-Husna, dhikr counter and prayer guide",
                   "Hijri calendar, religious days, Ramadan schedule and zakat calculator",
                   "Data stays on your phone, with backup and transfer options"],
        },
        "faq": {
            "tr": [("İnternet gerekiyor mu?", "Hayır. Namaz vakitleri telefonunda hesaplanır, internet olmadan da çalışır."),
                   ("Diyanet'in resmi uygulaması mı?", "Hayır. Altın Vakit bağımsız bir uygulamadır; Diyanet İşleri Başkanlığı'nın veya başka bir devlet kurumunun resmi uygulaması değildir."),
                   ("Verilerim nerede saklanıyor?", "Namaz takibi ve ayarların yalnızca telefonunda saklanır. Telefon değiştirirken yedekleme ve aktarma seçeneğini kullanabilirsin.")],
            "en": [("Do I need an internet connection?", "No. Prayer times are calculated on your phone and work offline."),
                   ("Is this an official Diyanet app?", "No. Altın Vakit is an independent app and is not an official app of the Presidency of Religious Affairs or any other state institution."),
                   ("Where is my data stored?", "Your prayer tracking and settings are stored only on your phone. Use the backup and transfer option when you change phones.")],
        },
        "privacy": {"location_ondevice": True, "ads": True, "local_only": True, "notifications": True},
        "shots": [],
    },
    {
        "slug": "acik-kasa",
        "who": {"tr": 'Bakkal, büfe, kafe, nalbur, butik gibi küçük işletmeler ve esnaf için. Defter tutmak yerine satışı, gideri, stoğu ve veresiyeyi telefondan takip etmek isteyenlere.', "en": 'For small businesses and shopkeepers such as grocers, kiosks, cafés, hardware stores and boutiques who want to track sales, expenses, stock and customer credit on their phone instead of a paper ledger.'},
        "kind": "app",
        # Masaüstü sürüm hazır olunca url ve version doldur:
        "desktop": {"windows": {"url": "", "version": "", "size": "", "note": {"tr": "Masaüstü sürümü yakında", "en": "Desktop version coming soon"}}},
        "name": "Açık Kasa",
        "full": {"tr": "Açık Kasa", "en": "Açık Kasa"},
        "status": "live",
        "play": "https://play.google.com/store/apps/details?id=com.zaferix.acik.kasa",
        "icon_url": "https://play-lh.googleusercontent.com/ACE5WlNAuIKpFoW8aRfdsFSEpQSm9ldJTOVfhm34P_Xd-5OkDspOzzbeCDkSSzc2cFoWPrfUlnffk2EfwES1Jg=w240-h480",
        "colors": ("#8b55a8", "#2d1840"),
        "category": {"tr": "Finans", "en": "Finance"},
        "ld_category": "FinanceApplication",
        "rating": "3+",
        "short": {
            "tr": "Gelirini, giderini ve nakit akışını en kolay şekilde yönet. Muhasebe cebinde.",
            "en": "Manage income, expenses and cash flow the easy way. Your bookkeeping, in your pocket.",
        },
        "long": {
            "tr": "Açık Kasa, küçük işletmeler ve esnaf için tasarlanmış, internet olmadan da çalışan bir kasa ve ön muhasebe uygulamasıdır. Satışlarını, giderlerini, stokunu ve veresiye hesaplarını tek yerden takip edebilir, raporlarını PDF olarak alabilirsin.",
            "en": "Açık Kasa is a cash register and bookkeeping app for small businesses that works even without an internet connection. Track sales, expenses, stock and customer credit accounts in one place, and export your reports as PDF.",
        },
        "features": {
            "tr": ["Hızlı gelir ve gider kaydı",
                   "Birden fazla kasa ve banka hesabını ayrı yönetme",
                   "Stok takibi ve barkod okuma",
                   "Veresiye ve cari hesap takibi",
                   "Günlük, haftalık ve aylık raporlar",
                   "Z raporu ve işlem özetlerini PDF olarak dışa aktarma",
                   "Yapay zekâ destekli yardımcı özellikler",
                   "Bulut yedekleme ve koyu mod"],
            "en": ["Quick income and expense entry",
                   "Separate management of multiple cash and bank accounts",
                   "Stock tracking and barcode scanning",
                   "Customer credit (veresiye) accounts",
                   "Daily, weekly and monthly reports",
                   "Export Z-reports and summaries as PDF",
                   "AI-assisted helper features",
                   "Cloud backup and dark mode"],
        },
        "faq": {
            "tr": [("İnternet olmadan çalışır mı?", "Evet. Açık Kasa çevrimdışı çalışacak şekilde tasarlandı; internet yalnızca bulut yedekleme ve yapay zekâ özellikleri için gerekir."),
                   ("Telefon değiştirince verilerim kaybolur mu?", "Bulut yedeklemeyi açtıysan hayır. Yeni telefonda hesabınla giriş yaparak verilerini geri yükleyebilirsin."),
                   ("Ücretli mi?", "Uygulama ücretsiz indirilir. Ek özellikler için Google Play üzerinden faturalanan Pro ve Business paketleri vardır."),
                   ("Hesabımı ve verilerimi nasıl silerim?", "Gizlilik politikasındaki \"Hesap ve veri silme\" bölümünde adımlar yer alıyor.")],
            "en": [("Does it work offline?", "Yes. Açık Kasa is built to work offline; an internet connection is only needed for cloud backup and AI features."),
                   ("Will I lose my data if I change phones?", "Not if cloud backup is on. Sign in on your new phone to restore your data."),
                   ("Is it free?", "The app is free to download. Pro and Business plans, billed through Google Play, unlock extra features."),
                   ("How do I delete my account and data?", "See the \"Account and data deletion\" section of the privacy policy.")],
        },
        "privacy": {"cloud_backup": True, "account": True, "ai_gemini": True, "camera_barcode": True,
                    "subscription": True, "business_data": True},
        "shots": [],
    },
    {
        "slug": "block-miner",
        "who": {"tr": 'Kısa molalarda kafa dağıtacak, kolay öğrenilen ama bırakması zor bir bulmaca arayan her yaştan oyuncu için.', "en": 'For players of all ages looking for an easy-to-learn, hard-to-put-down puzzle for short breaks.'},
        "kind": "game",
        "name": "Block Miner",
        "full": {"tr": "Block Miner", "en": "Block Miner"},
        "status": "live",
        "play": "https://play.google.com/store/apps/details?id=com.Zaferix.blockminer",
        "icon_url": "https://play-lh.googleusercontent.com/reGb9yhSleNkltvtQDskbVbyRyvUUpEI8paxCsqvK-FPQy6pI4bqmgJWmXdZLgVC4F2EJ4GvKrx2LG3xLFqS-w=w240-h480",
        "colors": ("#b8714f", "#4a2228"),
        "category": {"tr": "Oyun · Bulmaca", "en": "Game · Puzzle"},
        "ld_category": "GameApplication",
        "rating": "3+",
        "short": {
            "tr": "Eğlenceli ve zekâ dolu bir blok bulmacası. Blokları yerleştir, rekorunu kır.",
            "en": "A fun, clever block puzzle. Place the blocks and beat your high score.",
        },
        "long": {
            "tr": "Block Miner, kısa molalar için tasarlanmış bir blok yerleştirme bulmacasıdır. Öğrenmesi kolay, bırakması zor: blokları doğru yere koy, satırları temizle ve her oyunda rekorunu biraz daha yukarı taşı.",
            "en": "Block Miner is a block-placing puzzle made for short breaks. Easy to learn, hard to put down: place blocks in the right spot, clear lines and push your high score a little higher every game.",
        },
        "features": {
            "tr": ["Kolay öğrenilen, bırakması zor oynanış", "Rekor takibi", "Kısa molalara uygun oyun süresi", "Her yaşa uygun (3+)"],
            "en": ["Easy to learn, hard to put down", "High-score tracking", "Short sessions that fit any break", "Suitable for all ages (3+)"],
        },
        "faq": {
            "tr": [("Hangi yaşlar için uygun?", "Block Miner 3 yaş ve üzeri için derecelendirilmiştir.")],
            "en": [("What age is it for?", "Block Miner is rated for ages 3 and up.")],
        },
        "privacy": {"local_only": True},
        "shots": [],
    },
    {
        "slug": "cozoku",
        "who": {"tr": 'Şifre, kelime ve mantık bulmacalarını seven, kısa sürede çözülen ama düşündüren oyunlar arayanlar için.', "en": 'For fans of code, word and logic puzzles who want quick games that still make them think.'},
        "kind": "game",
        "name": "Çözoku",
        "full": {"tr": "Çözoku: Gizli Mesaj Bulmacası", "en": "Çözoku: Secret Message Puzzle"},
        "status": "beta",
        "play": "",   # yayına çıkınca Google Play linkini buraya yaz
        "icon_url": "",
        "colors": ("#c0479b", "#5a24a8"),
        "category": {"tr": "Oyun · Bulmaca", "en": "Game · Puzzle"},
        "ld_category": "GameApplication",
        "rating": "PEGI 3",
        "short": {
            "tr": "Gizli mesajları çözmeye dayalı yeni bulmaca oyunumuz. Şu an Google Play'de erken erişimde.",
            "en": "Our new puzzle game about cracking secret messages. Now in early access on Google Play.",
        },
        "long": {
            "tr": "Çözoku, gizli mesajları çözmeye dayalı bir bulmaca oyunudur. Şu an Google Play'de erken erişim ve test aşamasında; oyuncuların geri bildirimleriyle geliştirmeye devam ediyorum.",
            "en": "Çözoku is a puzzle game about cracking secret messages. It is currently in early access and testing on Google Play, and we keep improving it with player feedback.",
        },
        "features": {
            "tr": ["Gizli mesaj çözme bulmacaları", "Google Play başarıları", "Her yaşa uygun (PEGI 3)", "Erken erişimde: geri bildirimin oyunu şekillendiriyor"],
            "en": ["Secret-message puzzles", "Google Play achievements", "Suitable for all ages (PEGI 3)", "Early access: your feedback shapes the game"],
        },
        "faq": {
            "tr": [("Ne zaman yayınlanacak?", "Oyun şu an erken erişimde. Herkese açık sürüm hazır olduğunda bu sayfadan duyuracağız."),
                   ("Geri bildirimimi nasıl iletebilirim?", "Google Play'deki erken erişim geri bildirim alanından ya da e-postayla bize yazabilirsiniz.")],
            "en": [("When will it launch?", "The game is in early access right now. We'll announce the public release on this page."),
                   ("How do I send feedback?", "Use the early access feedback option on Google Play, or email us.")],
        },
        "privacy": {"ads": True, "iap": True, "play_games": True, "local_only": True},
        "shots": [],
    },
]

# ---------------------------------------------------------------- STRINGS
T = {
  "tr": {
    "lang": "tr", "other": "en", "other_label": "EN",
    "nav": [("#oyunlar", "Oyunlar"), ("#uygulamalar", "Uygulamalar"), ("#hakkimda", "Hakkımda"), ("#iletisim", "İletişim")],
    "games_label": "Oyunlar", "games_h": "Oyunlarımız", "games_p": "Kısa molalarda keyifle oynanacak, özenle tasarlanmış bulmaca oyunları.",
    "apps2_label": "Uygulamalar", "apps2_h": "Uygulamalarımız", "apps2_p": "Günlük hayatı ve işini kolaylaştıran, internetsiz de çalışabilen uygulamalar.",
    "dl_nav": "İndir", "dl_title": "İndirme merkezi", "dl_p": "Tüm oyun ve uygulamalarımız tek sayfada. Cihazınıza uygun sürümü seçin.",
    "dl_android": "Android", "dl_windows": "Windows", "dl_soon": "Yakında", "dl_get_win": "Windows için indir",
    "dl_version": "Sürüm", "dl_size": "Boyut", "dl_cta": "Tüm indirmeler →", "platforms": "Platformlar",
    "dl_win_note": "Masaüstü sürümleri hazır oldukça burada yayınlanacak.",
    "home_title": "Zaferix — Mobil oyun ve uygulama stüdyosu",
    "home_desc": "Zaferix, İstanbul merkezli mobil oyun ve uygulama stüdyosu. Altın Vakit, Açık Kasa, Block Miner ve Çözoku.",
    "hero_h": "Günlük hayata dokunan uygulamalar ve oyunlar geliştiriyorum.",
    "hero_p": "Zaferix, İstanbul merkezli bir mobil oyun ve uygulama stüdyosudur. Bulmaca oyunlarından işletme uygulamalarına kadar ürünlerimizi fikirden mağazaya kendimiz tasarlıyor, geliştiriyor ve yayınlıyoruz.",
    "cta1": "Oyunları keşfet", "cta2": "İndirme merkezi",
    "facts": [("3", "Google Play'de yayında"), ("1", "Erken erişimde oyun"), ("150+", "Toplam indirme")],
    "chip1": "Google Play'de yayında", "chip2": "Çözoku · erken erişim",
    "widget_t": "Zaferix", "widget_s": "Uygulamalar ve oyunlar",
    "apps_label": "Uygulamalar", "apps_h": "Google Play'deki uygulamalarım",
    "apps_p": "Her biri gerçek bir ihtiyaçtan doğdu: ibadet takibi, işletme muhasebesi ve kısa molalar için bulmacalar.",
    "live": "Yayında", "beta": "Erken erişim", "more": "Ayrıntılar →",
    "about_label": "Hakkımızda", "about_h": "Gerçek ihtiyaçlar için, uzun ömürlü ürünler.",
    "about_p": ["Zaferix, İstanbul'da kurulmuş bir mobil oyun ve uygulama stüdyosudur. Ürünlerimizi tasarımdan geliştirmeye, yayından pazarlamaya kadar kendi bünyemizde üretiyoruz.",
                "Modern, yapay zekâ destekli geliştirme süreçleri kullanıyoruz. Bu sayede hızlı ama özenli çalışıyor, ürünlerimizi kullanıcı geri bildirimleriyle sürekli geliştiriyoruz."],
    "skills": [("Mobil ve oyun", ["Flutter", "Dart", "Android", "Oyun tasarımı"]),
               ("Backend ve veri", ["Supabase", "Firebase", "n8n"]),
               ("Masaüstü", ["C#", ".NET", "WPF"]),
               ("Süreç", ["Yapay zekâ destekli geliştirme", "Ürün yönetimi", "Pazarlama"])],
    "how_label": "Nasıl çalışıyoruz", "how_h": "Fikirden mağazaya, uçtan uca.",
    "steps": [("Fikir", "Gerçek bir ihtiyaçtan yola çıkıp en sade çözümü tasarlıyoruz."),
              ("Geliştirme", "Hızlı, çevrimdışı da çalışabilen uygulamalar geliştiriyoruz."),
              ("Test", "Kapalı test ve erken erişimle gerçek kullanıcılardan geri bildirim topluyoruz."),
              ("Yayın ve büyüme", "Mağazaya çıkarıyor, geri bildirimlerle sürekli güncelliyoruz.")],
    "work_label": "Hizmetler", "work_h": "Projenizi birlikte hayata geçirelim.",
    "work": [("Mobil uygulama", "Flutter ile Android ve iOS uygulamaları."), ("Backend", "Supabase ve Firebase ile veri ve kullanıcı altyapısı."), ("Otomasyon", "n8n ile iş akışı otomasyonları.")],
    "contact_label": "İletişim", "contact_h": "Soru, geri bildirim ya da iş birliği?",
    "contact_p": "Ürünlerimizle ilgili destek, öneri veya iş birliği için bize e-postayla ulaşabilirsiniz. Destek ekibimiz genellikle birkaç gün içinde dönüş yapar.",
    "copy": "Adresi kopyala", "copied": "Kopyalandı",
    "play_btn": "Google Play'den indir", "soon_btn": "Yakında Google Play'de",
    "back": "← Tüm uygulamalar", "features_h": "Öne çıkan özellikler", "faq_h": "Sık sorulan sorular",
    "shots_h": "Ekran görüntüleri",
    "info": "Bilgiler", "i_dev": "Geliştirici", "i_cat": "Kategori", "i_plat": "Platform", "i_age": "Yaş sınırı", "i_status": "Durum",
    "support_h": "Destek", "support_p": "Bir sorun mu yaşıyorsunuz ya da bir öneriniz mi var? Bize yazın:",
    "privacy_link": "Gizlilik politikası", "privacy_all": "Gizlilik politikaları",
    "privacy_index_p": "Her uygulamanın gizlilik politikası ayrıdır. İlgili uygulamayı seç:",
    "footer_apps": "Ürünler", "rights": "Tüm hakları saklıdır.",
    "nf_h": "Sayfa bulunamadı", "nf_p": "Aradığın sayfa taşınmış ya da hiç var olmamış olabilir.", "nf_btn": "Ana sayfaya dön",
    "menu": "Menü",
    "what_h": "Ne işe yarar?", "who_h": "Kimler için?", "see_shots": "Ekran görüntüleri",
    "prev": "Önceki", "next": "Sonraki", "close": "Kapat",
    "h1": "Oyunlar ve uygulamalar.<span> Özenle tasarlandı.</span>",
    "k_badge": "Yeni", "k_text": "Çözoku erken erişimde",
    "stats": [("4", "Oyun ve uygulama"), ("3", "Google Play'de yayında"), ("2", "Platform: Android ve Windows"), ("TR · EN", "İki dilde destek")],
    "pb_small": "Şimdi indir", "wb_small": "Masaüstü için",
    "m_product": "Ürün", "m_h": "Tüm indirmeler tek yerde.", "m_p": "Her ürünün hangi platformda olduğunu buradan görün, tek tıkla indirin.",
    "foot_blurb": "İstanbul merkezli mobil oyun ve uygulama stüdyosu. Günlük hayatı kolaylaştıran, sade ve özenli ürünler.",
    "foot_site": "Site", "totop": "Başa dön",
  },
  "en": {
    "lang": "en", "other": "tr", "other_label": "TR",
    "nav": [("#games", "Games"), ("#apps", "Apps"), ("#about", "About"), ("#contact", "Contact")],
    "games_label": "Games", "games_h": "Our games", "games_p": "Carefully designed puzzle games for a short break.",
    "apps2_label": "Apps", "apps2_h": "Our apps", "apps2_p": "Apps that make daily life and work easier, and keep working offline.",
    "dl_nav": "Download", "dl_title": "Download center", "dl_p": "All our games and apps on one page. Pick the version for your device.",
    "dl_android": "Android", "dl_windows": "Windows", "dl_soon": "Coming soon", "dl_get_win": "Download for Windows",
    "dl_version": "Version", "dl_size": "Size", "dl_cta": "All downloads →", "platforms": "Platforms",
    "dl_win_note": "Desktop versions will be published here as they become ready.",
    "home_title": "Zaferix — Mobile game & app studio",
    "home_desc": "Zaferix is an Istanbul-based mobile game and app studio. Altın Vakit, Açık Kasa, Block Miner and Çözoku.",
    "hero_h": "I build apps and games for everyday life.",
    "hero_p": "Zaferix is an Istanbul-based mobile game and app studio. From puzzle games to business apps, we design, build and ship our products in-house, from idea to store.",
    "cta1": "Explore the games", "cta2": "Download center",
    "facts": [("3", "Live on Google Play"), ("1", "Game in early access"), ("150+", "Total downloads")],
    "chip1": "Live on Google Play", "chip2": "Çözoku · early access",
    "widget_t": "Zaferix", "widget_s": "Apps and games",
    "apps_label": "Apps", "apps_h": "My apps on Google Play",
    "apps_p": "Each one started from a real need: prayer tracking, small-business bookkeeping and puzzles for short breaks.",
    "live": "Live", "beta": "Early access", "more": "Details →",
    "about_label": "About us", "about_h": "Long-lasting products for real needs.",
    "about_p": ["Zaferix is a mobile game and app studio founded in Istanbul. We build our products in-house, from design and development to publishing and marketing.",
                "We use modern, AI-assisted development processes, which let us move fast without cutting corners and keep improving our products with user feedback."],
    "skills": [("Mobile and games", ["Flutter", "Dart", "Android", "Game design"]),
               ("Backend and data", ["Supabase", "Firebase", "n8n"]),
               ("Desktop", ["C#", ".NET", "WPF"]),
               ("Process", ["AI-assisted development", "Product management", "Marketing"])],
    "how_label": "How we work", "how_h": "From idea to store, end to end.",
    "steps": [("Idea", "We start from a real need and design the simplest solution."),
              ("Build", "We build fast apps that keep working offline."),
              ("Test", "Closed testing and early access bring feedback from real users."),
              ("Launch and grow", "We ship to the store and keep improving with feedback.")],
    "work_label": "Services", "work_h": "Let's build your project together.",
    "work": [("Mobile apps", "Android and iOS apps with Flutter."), ("Backend", "Data and user infrastructure with Supabase and Firebase."), ("Automation", "Workflow automation with n8n.")],
    "contact_label": "Contact", "contact_h": "Questions, feedback or a collaboration?",
    "contact_p": "Email us for product support, suggestions or partnerships. Our support team usually replies within a few days.",
    "copy": "Copy address", "copied": "Copied",
    "play_btn": "Get it on Google Play", "soon_btn": "Coming to Google Play",
    "back": "← All apps", "features_h": "Highlights", "faq_h": "FAQ",
    "shots_h": "Screenshots",
    "info": "Details", "i_dev": "Developer", "i_cat": "Category", "i_plat": "Platform", "i_age": "Rating", "i_status": "Status",
    "support_h": "Support", "support_p": "Having a problem or got a suggestion? Email us:",
    "privacy_link": "Privacy policy", "privacy_all": "Privacy policies",
    "privacy_index_p": "Each app has its own privacy policy. Choose an app:",
    "footer_apps": "Products", "rights": "All rights reserved.",
    "nf_h": "Page not found", "nf_p": "The page you're looking for may have moved or never existed.", "nf_btn": "Back to home",
    "menu": "Menu",
    "what_h": "What does it do?", "who_h": "Who is it for?", "see_shots": "Screenshots",
    "prev": "Previous", "next": "Next", "close": "Close",
    "h1": "Games and apps.<span> Crafted with care.</span>",
    "k_badge": "New", "k_text": "Çözoku is in early access",
    "stats": [("4", "Games and apps"), ("3", "Live on Google Play"), ("2", "Platforms: Android and Windows"), ("TR · EN", "Support in two languages")],
    "pb_small": "Get it on", "wb_small": "For desktop",
    "m_product": "Product", "m_h": "Every download in one place.", "m_p": "See which platforms each game and app is on, and download in one click.",
    "foot_blurb": "Istanbul-based mobile game and app studio. Simple, carefully made products for everyday life.",
    "foot_site": "Site", "totop": "Back to top",
  },
}

# ---------------------------------------------------------------- PATHS
def p_home(l): return "index.html" if l == "tr" else "en/index.html"
def p_app(l, s): return f"uygulamalar/{s}.html" if l == "tr" else f"en/apps/{s}.html"
def p_priv(l, s): return f"gizlilik/{s}.html" if l == "tr" else f"en/privacy/{s}.html"
def p_dl(l): return "indir.html" if l == "tr" else "en/download.html"
def p_priv_idx(l): return "gizlilik.html" if l == "tr" else "en/privacy.html"

def rel(frm, to):
    up = frm.count("/")
    return "../" * up + to

e = html.escape

PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.6 2.3 13.8 12 3.6 21.7c-.4-.2-.6-.6-.6-1.1V3.4c0-.5.2-.9.6-1.1Z" fill="#34A853"/>'
            '<path d="m17.3 8.5-3.5 3.5-10.2-9.7c.3-.2.8-.2 1.2 0l12.5 6.2Z" fill="#EA4335"/>'
            '<path d="m17.3 15.5-12.5 6.2c-.4.2-.9.2-1.2 0L13.8 12l3.5 3.5Z" fill="#4285F4"/>'
            '<path d="M20.5 10.2c.9.4.9 1.7 0 2.2l-3.2 1.6L13.8 12l3.5-3.5 3.2 1.7Z" fill="#FBBC04"/></svg>')

def icon_src(a, frm):
    local = os.path.join(ROOT, "assets", "icons", a["slug"] + ".png")
    if os.path.exists(local):
        return rel(frm, f"assets/icons/{a['slug']}.png")
    return a["icon_url"]

def icon(a, frm):
    initials = "".join(w[0] for w in a["name"].split()[:2]).upper()
    src = icon_src(a, frm)
    img = f'<img src="{e(src)}" alt="" loading="lazy" onerror="this.remove()">' if src else ""
    return f'<span class="ico" style="--a:{a["colors"][0]};--b:{a["colors"][1]}" aria-hidden="true"><em>{e(initials)}</em>{img}</span>'

def play_button(a, l):
    t = T[l]
    if a["play"]:
        return f'<a class="play" href="{e(a["play"])}" target="_blank" rel="noopener">{PLAY_SVG}<span><small>{t["pb_small"]}</small>Google Play</span></a>'
    return f'<span class="play off">{PLAY_SVG}<span><small>{t["dl_soon"]}</small>Google Play</span></span>'

def tag(a, l):
    return f'<span class="tag {"live" if a["status"]=="live" else "beta"}">{T[l]["live" if a["status"]=="live" else "beta"]}</span>'

WIN_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 5.5 10.5 4.4v7.1H3zm8.4-1.2L21 3v8.5h-9.6zM3 12.5h7.5v7.1L3 18.5zm8.4 0H21V21l-9.6-1.3z"/></svg>'

def win_info(a):
    return (a.get("desktop") or {}).get("windows")

def win_button(a, l):
    w = win_info(a)
    if not w: return ""
    t = T[l]
    if w["url"]:
        meta = " · ".join(x for x in [w.get("version") and f'v{w["version"]}', w.get("size")] if x) or t["wb_small"]
        return f'<a class="play win" href="{e(w["url"])}" target="_blank" rel="noopener">{WIN_SVG}<span><small>{e(meta)}</small>Windows</span></a>'
    return f'<span class="play off">{WIN_SVG}<span><small>{t["dl_soon"]}</small>Windows</span></span>'

def matrix(l, path):
    t = T[l]
    rows = f'<div class="mrow"><span>{t["m_product"]}</span><span>Android</span><span>Windows</span></div>'
    for a in sorted(APPS, key=lambda x: x["kind"] != "game"):
        href = rel(path, p_app(l, a["slug"]))
        andr = (f'<a href="{e(a["play"])}" target="_blank" rel="noopener">{PLAY_SVG}Google Play</a>' if a["play"]
                else f'<span>{PLAY_SVG}{t["dl_soon"]}</span>')
        w = win_info(a)
        if w and w["url"]: win = f'<a class="w" href="{e(w["url"])}" target="_blank" rel="noopener">{WIN_SVG}{t["dl_windows"]}</a>'
        elif w: win = f'<span>{WIN_SVG}{t["dl_soon"]}</span>'
        else: win = f'<span>—</span>'
        rows += f'''<div class="mrow" style="--a:{a["colors"][0]};--b:{a["colors"][1]}"><a class="mname" href="{href}">{icon(a, path)}<span><b>{e(a["name"])}</b><small>{e(a["category"][l])}</small></span></a><div class="mcell">{andr}</div><div class="mcell">{win}</div></div>'''
    return f'<div class="matrix rv">{rows}</div>'

def plat_icons(a):
    out = '<span class="plat" title="Android"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.6 9.5 19.4 6.4a.4.4 0 0 0-.7-.4l-1.8 3.1A11 11 0 0 0 12 8c-1.8 0-3.4.4-4.9 1.1L5.3 6a.4.4 0 1 0-.7.4l1.8 3.1A10 10 0 0 0 1.5 17.5h21a10 10 0 0 0-4.9-8zM7 14.8a1 1 0 1 1 0-2 1 1 0 0 1 0 2zm10 0a1 1 0 1 1 0-2 1 1 0 0 1 0 2z"/></svg></span>'
    if win_info(a): out += f'<span class="plat" title="Windows">{WIN_SVG}</span>'
    return f'<span class="plats">{out}</span>'

# ---------------------------------------------------------------- LAYOUT
def layout(l, path, title, desc, body, alt_path, ld=None, home=False):
    t = T[l]
    css = rel(path, "assets/style.css")
    fav = rel(path, "assets/favicon.svg")
    url = SITE["url"].rstrip("/") + "/" + path.replace("index.html", "")
    alt_url = SITE["url"].rstrip("/") + "/" + alt_path.replace("index.html", "")
    hl = {"tr": "tr", "en": "en"}
    if home:
        nav_links = "".join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in t["nav"])
    else:
        nav_links = "".join(f'<li><a href="{rel(path, p_home(l))}{h}">{e(n)}</a></li>' for h, n in t["nav"])
    ld_html = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    year = SITE["updated"][:4]
    footer_apps = "".join(f'<a href="{rel(path, p_app(l, a["slug"]))}">{e(a["name"])}</a>' for a in APPS)
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(url)}">
<link rel="alternate" hreflang="{l}" href="{e(url)}">
<link rel="alternate" hreflang="{t['other']}" href="{e(alt_url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE['brand']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{SITE['url'].rstrip('/')}/assets/og.png">
<meta property="og:locale" content="{'tr_TR' if l=='tr' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#08090c">
<link rel="icon" href="{fav}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{rel(path, 'assets/apple-touch-icon.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}">
{ld_html}
</head>
<body id="top">
<header class="nav" id="nav">
  <div class="wrap">
    <a class="logo" href="{rel(path, p_home(l))}"><img src="{fav}" alt="">{SITE['brand']}</a>
    <button class="menu-btn" id="menuBtn" aria-label="{t['menu']}" aria-expanded="false" aria-controls="navList">☰</button>
    <ul id="navList">{nav_links}<li><a class="nav-dl" href="{rel(path, p_dl(l))}">{t['dl_nav']}</a></li><li><a class="lang" href="{rel(path, alt_path)}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a></li></ul>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap fgrid">
    <div class="fbrand">
      <a class="logo" href="{rel(path, p_home(l))}"><img src="{fav}" alt="">{SITE['brand']}</a>
      <p>{t['foot_blurb']}</p>
      <a class="fmail" href="mailto:{SITE['email']}">{SITE['email']}</a>
    </div>
    <div><h4>{t['footer_apps']}</h4>{footer_apps}</div>
    <div><h4>{t['foot_site']}</h4><a href="{rel(path, p_home(l))}{t['nav'][2][0]}">{t['nav'][2][1]}</a><a href="{rel(path, p_home(l))}{t['nav'][3][0]}">{t['nav'][3][1]}</a><a href="{rel(path, p_dl(l))}">{t['dl_title']}</a><a href="{rel(path, p_priv_idx(l))}">{t['privacy_all']}</a><a href="{rel(path, alt_path)}">{'English' if l=='tr' else 'Türkçe'}</a></div>
  </div>
  <div class="wrap fbottom"><span>© {year} {SITE['brand']} · {SITE['city'][l]}. {t['rights']}</span><a href="#top" class="totop">{t['totop']} ↑</a></div>
</footer>
<script>
{{
  const nav=document.getElementById('nav'),btn=document.getElementById('menuBtn');
  btn.addEventListener('click',()=>{{const o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)}});
  document.querySelectorAll('#navList a').forEach(a=>a.addEventListener('click',()=>nav.classList.remove('open')));
  const rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){{const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{threshold:.1}});rv.forEach(el=>io.observe(el))}}else rv.forEach(el=>el.classList.add('in'));
  const row=document.getElementById('shotRow');
  if(row){{
    document.querySelectorAll('.sbtn').forEach(b=>b.addEventListener('click',()=>row.scrollBy({{left:+b.dataset.dir*row.clientWidth*.8,behavior:'smooth'}})));
    const lb=document.getElementById('lb'),im=lb.querySelector('img'),src=[...row.querySelectorAll('img')].map(i=>i.src);let k=0;
    const show=i=>{{k=(i+src.length)%src.length;im.src=src[k];lb.hidden=false}};
    row.querySelectorAll('.shot').forEach(b=>b.addEventListener('click',()=>show(+b.dataset.i)));
    lb.querySelector('.lb-x').onclick=()=>lb.hidden=true;lb.querySelector('.lb-p').onclick=()=>show(k-1);lb.querySelector('.lb-n').onclick=()=>show(k+1);
    lb.addEventListener('click',ev=>{{if(ev.target===lb)lb.hidden=true}});
    document.addEventListener('keydown',ev=>{{if(lb.hidden)return;if(ev.key==='Escape')lb.hidden=true;if(ev.key==='ArrowLeft')show(k-1);if(ev.key==='ArrowRight')show(k+1)}});
  }}
  document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.dataset.copy);b.textContent=b.dataset.done}}catch(err){{}}}}));
}}
</script>
</body>
</html>
'''

# ---------------------------------------------------------------- HOME
def home(l):
    t = T[l]; path = p_home(l)
    ids = {"tr": ("oyunlar", "uygulamalar", "platformlar", "hakkimda", "iletisim"),
           "en": ("games", "apps", "platforms", "about", "contact")}[l]
    tiles = "".join(f'''<a class="tile" href="{rel(path, p_app(l, a["slug"]))}" style="--a:{a["colors"][0]};--b:{a["colors"][1]}">{icon(a, path)}<div><b>{e(a["name"])}</b><small><span class="dot{"" if a["status"]=="live" else " y"}"></span>{t["live"] if a["status"]=="live" else t["beta"]}</small></div></a>''' for a in APPS)
    stats = "".join(f"<div><strong>{e(x)}</strong><span>{e(y)}</span></div>" for x, y in t["stats"])

    def spots(kind):
        out = ""; i = 0
        for a in [x for x in APPS if x["kind"] == kind]:
            href = rel(path, p_app(l, a["slug"]))
            feats = "".join(f"<li>{e(x)}</li>" for x in a["features"][l][:4])
            if a["shots"]:
                sh = a["shots"][:3]
                stage_inner = '<div class="fan">' + "".join(f'<img src="{rel(path, x)}" alt="" loading="lazy">' for x in sh) + '</div>'
            else:
                stage_inner = f'<div class="device"><div class="scr">{icon(a, path)}<b>{e(a["name"])}</b><i></i></div></div>'
            desk = ""
            if win_info(a):
                desk = f'<div class="desk"><div class="scr2">{e(a["name"])}</div><span>Windows · {t["dl_soon"] if not win_info(a)["url"] else t["live"]}</span></div>'
            out += f'''<article class="spot rv{" rev" if i % 2 else ""}" style="--a:{a["colors"][0]};--b:{a["colors"][1]}">
  <div class="info">
    <div class="meta">{icon(a, path)}<div><div class="cat">{e(a["category"][l])}</div>{tag(a, l)}</div></div>
    <h3><a href="{href}">{e(a["full"][l])}</a></h3>
    <p>{e(a["short"][l])}</p>
    <ul>{feats}</ul>
    <div class="btns">{play_button(a, l)}{win_button(a, l)}</div>
    <a class="detail" href="{href}">{t["more"]}</a>
  </div>
  <a class="stage" href="{href}#shots" aria-label="{e(a["name"])} {t["see_shots"]}" tabindex="-1">{stage_inner}{desk}</a>
</article>'''
            i += 1
        return out

    skills = "".join(f'<div><h4>{e(h)}</h4><div class="pills">{"".join(f"<span>{e(x)}</span>" for x in ss)}</div></div>' for h, ss in t["skills"])
    steps = "".join(f'<div class="step"><span class="n">{i+1:02d}</span><b>{e(h)}</b><p>{e(p)}</p></div>' for i, (h, p) in enumerate(t["steps"]))
    socials = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in SITE["socials"].items() if u)
    socials_html = f'<div class="socials">{socials}</div>' if socials else ""
    body = f'''
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <span class="kicker"><b>{t["k_badge"]}</b>{t["k_text"]}</span>
      <h1>{t["h1"]}</h1>
      <p class="sub">{e(t["hero_p"])}</p>
      <div class="actions">
        <a class="btn btn-main" href="#{ids[0]}">{t["cta1"]}</a>
        <a class="btn btn-ghost" href="{rel(path, p_dl(l))}">{t["cta2"]}</a>
      </div>
    </div>
    <div class="showroom" aria-hidden="true"><div class="tiles">{tiles}</div></div>
  </div>
  <div class="wrap stats">{stats}</div>
</section>

<section class="band" id="{ids[0]}">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="label">{t["games_label"]}</span><h2>{t["games_h"]}</h2><p class="lead">{e(t["games_p"])}</p></div></div>
    {spots("game")}
  </div>
</section>

<section class="band" id="{ids[1]}" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="label">{t["apps2_label"]}</span><h2>{t["apps2_h"]}</h2><p class="lead">{e(t["apps2_p"])}</p></div></div>
    {spots("app")}
  </div>
</section>

<section class="band" id="{ids[2]}" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="label">{t["platforms"]}</span><h2>{t["m_h"]}</h2><p class="lead">{e(t["m_p"])}</p></div><a class="btn btn-ghost" href="{rel(path, p_dl(l))}">{t["dl_cta"]}</a></div>
    {matrix(l, path)}
  </div>
</section>

<section class="band" id="{ids[3]}" style="padding-top:0">
  <div class="wrap">
    <div class="about">
      <div class="rv"><span class="label">{t["about_label"]}</span><h2>{e(t["about_h"])}</h2>{"".join(f"<p>{e(p)}</p>" for p in t["about_p"])}</div>
      <div class="skills rv">{skills}</div>
    </div>
    <div class="steps rv">{steps}</div>
  </div>
</section>

<section class="band" id="{ids[4]}" style="padding-top:0">
  <div class="wrap">
    <div class="contact rv">
      <div><span class="label">{t["contact_label"]}</span><h2>{e(t["contact_h"])}</h2><p>{e(t["contact_p"])}</p></div>
      <div class="side">
        <a class="mail" href="mailto:{SITE["email"]}">{SITE["email"]}</a>
        <button class="copy" data-copy="{SITE["email"]}" data-done="{t["copied"]}">{t["copy"]}</button>
        {socials_html}
      </div>
    </div>
  </div>
</section>'''
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": SITE["brand"],
          "url": SITE["url"], "email": SITE["email"], "logo": SITE["url"].rstrip("/") + "/assets/apple-touch-icon.png",
          "address": {"@type": "PostalAddress", "addressLocality": "Istanbul", "addressCountry": "TR"},
          "sameAs": [u for u in SITE["socials"].values() if u] + [SITE["play_dev"]]}
    return path, layout(l, path, t["home_title"], t["home_desc"], body, p_home(t["other"]), ld, home=True)

# ---------------------------------------------------------------- APP PAGE
def app_page(l, a):
    t = T[l]; path = p_app(l, a["slug"])
    feats = "".join(f"<li>{e(f)}</li>" for f in a["features"][l])
    faq = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(ans)}</p></details>' for q, ans in a["faq"][l])
    shots = ""
    if a["shots"]:
        imgs = "".join(f'<button class="shot" data-i="{i}" aria-label="{e(a["name"])} {i+1}"><img src="{rel(path, x)}" alt="{e(a["name"])} — {t["see_shots"]} {i+1}" loading="lazy"></button>' for i, x in enumerate(a["shots"]))
        shots = f'''<section class="band shots-band" id="shots" style="--a:{a["colors"][0]};--b:{a["colors"][1]}"><div class="wrap">
  <div class="sec-head"><div><span class="label">{t["see_shots"]}</span><h2>{e(a["name"])}</h2></div>
  <div class="snav"><button class="sbtn" data-dir="-1" aria-label="{t["prev"]}">←</button><button class="sbtn" data-dir="1" aria-label="{t["next"]}">→</button></div></div>
  <div class="shots" id="shotRow">{imgs}</div>
</div></section>
<div class="lb" id="lb" hidden><button class="lb-x" aria-label="{t["close"]}">×</button><button class="lb-p" aria-label="{t["prev"]}">‹</button><img alt=""><button class="lb-n" aria-label="{t["next"]}">›</button></div>'''
    status = t["live"] if a["status"] == "live" else t["beta"]
    subject = html.escape(f"{a['name']} - {t['support_h']}")
    body = f'''
<section class="app-hero" style="--a:{a["colors"][0]};--b:{a["colors"][1]}">
  <div class="wrap">
    {icon(a, path)}
    <div>
      <a class="crumb" href="{rel(path, p_home(l))}#{({"tr":{"game":"oyunlar","app":"uygulamalar"},"en":{"game":"games","app":"apps"}})[l][a["kind"]]}">{t["back"]}</a>
      <h1>{e(a["full"][l])}</h1>
      <p class="lead">{e(a["short"][l])}</p>
      <div class="row">{play_button(a, l)}{win_button(a, l)}{tag(a, l)}</div>
    </div>
  </div>
</section>
{shots}
<section class="band" style="--a:{a["colors"][0]};--b:{a["colors"][1]}">
  <div class="wrap two">
    <div>
      <h2 style="font-size:28px">{t["what_h"]}</h2>
      <p style="font-size:18px;margin-top:12px">{e(a["long"][l])}</p>
      <h2 style="margin-top:40px;font-size:28px">{t["who_h"]}</h2>
      <p style="font-size:18px;margin-top:12px;color:#c6cbd8">{e(a["who"][l])}</p>
      <h2 style="margin-top:40px;font-size:28px">{t["features_h"]}</h2>
      <ul class="feat">{feats}</ul>
      <h2 style="margin-top:48px;font-size:28px">{t["faq_h"]}</h2>
      <div style="margin-top:8px">{faq}</div>
    </div>
    <aside class="side-card">
      <h3>{t["info"]}</h3>
      <dl>
        <dt>{t["i_dev"]}</dt><dd>{SITE["brand"]}</dd>
        <dt>{t["i_cat"]}</dt><dd>{e(a["category"][l])}</dd>
        <dt>{t["i_plat"]}</dt><dd>{("Android, Windows" if win_info(a)["url"] else f"Android · Windows ({t['dl_soon'].lower()})") if win_info(a) else "Android"}</dd>
        <dt>{t["i_age"]}</dt><dd>{e(a["rating"])}</dd>
        <dt>{t["i_status"]}</dt><dd>{status}</dd>
      </dl>
      <h3 style="margin-top:8px">{t["support_h"]}</h3>
      <p class="muted" style="font-size:15px">{t["support_p"]}</p>
      <a href="mailto:{SITE["email"]}?subject={subject}" style="font-weight:700;word-break:break-all">{SITE["email"]}</a>
      <a href="{rel(path, p_priv(l, a["slug"]))}" style="font-weight:600">{t["privacy_link"]} →</a>
    </aside>
  </div>
</section>'''
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["full"][l],
          "operatingSystem": "ANDROID", "applicationCategory": a["ld_category"],
          "description": a["long"][l], "author": {"@type": "Organization", "name": SITE["brand"]},
          "url": SITE["url"].rstrip("/") + "/" + path}
    if a["play"]:
        ld["installUrl"] = a["play"]
    title = f'{a["full"][l]} — {SITE["brand"]}'
    return path, layout(l, path, title, a["short"][l], body, p_app(t["other"], a["slug"]), ld)

# ---------------------------------------------------------------- PRIVACY
def privacy_sections(l, a):
    f = a["privacy"]; em = SITE["email"]; name = a["full"][l]
    if l == "tr":
        collect, third = [], []
        if f.get("local_only"): collect.append("Uygulama içindeki ilerlemen, ayarların ve kayıtların <strong>yalnızca cihazında</strong> saklanır; bu verileri bizim sunucumuza göndermeyiz.")
        if f.get("location_ondevice"): collect.append("<strong>Konum:</strong> İzin verirsen bulunduğun ilçeyi tespit etmek için cihazının konumu kullanılır. Konum yalnızca cihazında işlenir, bize gönderilmez ve saklanmaz. İzin vermezsen ilçeni elle seçebilirsin.")
        if f.get("notifications"): collect.append("<strong>Bildirimler ve alarmlar:</strong> Ezan ve alarm bildirimleri cihazında yerel olarak planlanır.")
        if f.get("business_data"): collect.append("<strong>İşletme kayıtların:</strong> Girdiğin satış, gider, stok, kasa ve veresiye (müşteri adı ve borç bilgisi dahil) kayıtları öncelikle cihazında saklanır. Müşterilerine ait bilgileri uygulamaya girerken bu kişilerin bilgilerini işleme yetkinin olduğundan sen sorumlusun.")
        if f.get("account"): collect.append("<strong>Hesap bilgileri:</strong> Bulut yedeklemeyi kullanmak için hesap oluşturduğunda e-posta adresin ve hesap kimliğin saklanır.")
        if f.get("cloud_backup"): collect.append("<strong>Bulut yedekleme:</strong> Yedeklemeyi açarsan işletme kayıtların, telefon değiştirdiğinde geri yükleyebilmen için bulut sunucularımızda (Supabase) saklanır.")
        if f.get("camera_barcode"): collect.append("<strong>Kamera:</strong> Barkod okutmak için kamera izni istenir. Görüntüler yalnızca barkodu okumak için anlık işlenir; kaydedilmez veya gönderilmez.")
        if f.get("ai_gemini"): third.append("<strong>Google Gemini (yapay zekâ):</strong> Yapay zekâ özelliklerini kullandığında yazdığın istek ve gerekli kayıt özetleri yanıt üretmek için Google'ın Gemini API'sine gönderilir. Bu özellikleri kullanmazsan veri gönderilmez.")
        if f.get("cloud_backup"): third.append("<strong>Supabase:</strong> Hesap ve bulut yedekleme altyapısı.")
        if f.get("ads"): third.append("<strong>Reklam sağlayıcısı (Google AdMob):</strong> Uygulama reklam içerir. Reklam sağlayıcısı reklam kimliği, cihaz bilgileri ve yaklaşık konum gibi verileri reklam göstermek ve ölçmek için toplayabilir. Kişiselleştirilmiş reklamları cihazının ayarlarından kapatabilirsin.")
        if f.get("iap") or f.get("subscription"): third.append("<strong>Google Play Faturalandırma:</strong> Satın almalar ve abonelikler Google Play üzerinden yapılır. Ödeme bilgilerini biz görmeyiz.")
        if f.get("play_games"): third.append("<strong>Google Play Games:</strong> Başarılar için Google Play Games hesabın kullanılır.")
        if not third: third.append("Uygulama, verilerini işleyen üçüncü taraf analiz veya reklam hizmeti kullanmaz. Uygulama Google Play üzerinden dağıtılır ve Google'ın kendi politikalarına tabidir.")
        if f.get("account"):
            delete = (f'<h2 id="hesap-silme">Hesap ve veri silme</h2><p>Hesabını ve bulutta saklanan tüm verilerini silmek için <strong>{em}</strong> adresine, hesabında kullandığın e-posta adresinden "Hesap silme – {e(a["name"])}" konulu bir e-posta gönder. Talebin 30 gün içinde işlenir ve hesabın ile bulut yedeklerin kalıcı olarak silinir. Cihazındaki veriler uygulamayı kaldırdığında silinir. Yasal olarak saklamamız gereken kayıtlar varsa, yalnızca gereken süre boyunca tutulur.</p>')
        else:
            delete = '<h2>Veri silme</h2><p>Verilerin cihazında saklandığı için uygulamayı kaldırdığında ya da uygulama verilerini temizlediğinde silinir.</p>'
        return f'''
<p>Bu politika, {SITE["brand"]} tarafından geliştirilen <strong>{e(name)}</strong> uygulamasının hangi verileri nasıl işlediğini açıklar.</p>
<h2>Topladığımız ve işlediğimiz veriler</h2><ul>{"".join(f"<li>{x}</li>" for x in collect)}</ul>
<p>Verilerini satmayız ve yukarıda belirtilenler dışında üçüncü kişilerle paylaşmayız.</p>
<h2>Üçüncü taraf hizmetler</h2><ul>{"".join(f"<li>{x}</li>" for x in third)}</ul>
{delete}
<h2>Çocuklar</h2><p>Uygulama genel kitleye yöneliktir. 13 yaşından küçük çocuklardan bilerek kişisel veri toplamayız.</p>
<h2>Güvenlik</h2><p>Verilerini korumak için makul teknik önlemler alırız; sunucuya giden veriler şifreli bağlantı (HTTPS) üzerinden iletilir.</p>
<h2>Haklarınız</h2><p>6698 sayılı KVKK ve geçerli diğer mevzuat kapsamında verilerine erişme, düzeltilmesini veya silinmesini isteme haklarına sahipsin. Talepler için {em} adresine yazabilirsin.</p>
<h2>Değişiklikler</h2><p>Bu politikayı güncellediğimizde bu sayfadaki tarih değişir.</p>
<h2>İletişim</h2><p>{SITE["brand"]}, İstanbul, Türkiye · <a href="mailto:{em}">{em}</a></p>'''
    else:
        collect, third = [], []
        if f.get("local_only"): collect.append("Your progress, settings and records are stored <strong>only on your device</strong>; we do not send them to our servers.")
        if f.get("location_ondevice"): collect.append("<strong>Location:</strong> If you allow it, your device location is used to detect your district. It is processed only on your device, never sent to us and never stored. Without permission, you can pick your district manually.")
        if f.get("notifications"): collect.append("<strong>Notifications and alarms:</strong> Adhan and alarm notifications are scheduled locally on your device.")
        if f.get("business_data"): collect.append("<strong>Your business records:</strong> Sales, expenses, stock, cash and customer credit records (including customer names and balances) are stored on your device first. You are responsible for having the right to process the details of customers you enter.")
        if f.get("account"): collect.append("<strong>Account details:</strong> When you create an account for cloud backup, your email address and account ID are stored.")
        if f.get("cloud_backup"): collect.append("<strong>Cloud backup:</strong> If you turn on backup, your business records are stored on our cloud servers (Supabase) so you can restore them on a new phone.")
        if f.get("camera_barcode"): collect.append("<strong>Camera:</strong> Camera permission is requested to scan barcodes. Images are processed only in the moment to read the barcode; they are not saved or sent.")
        if f.get("ai_gemini"): third.append("<strong>Google Gemini (AI):</strong> When you use AI features, your request and the necessary record summaries are sent to Google's Gemini API to generate a response. Nothing is sent if you don't use these features.")
        if f.get("cloud_backup"): third.append("<strong>Supabase:</strong> Account and cloud backup infrastructure.")
        if f.get("ads"): third.append("<strong>Ad provider (Google AdMob):</strong> The app shows ads. The ad provider may collect data such as advertising ID, device information and approximate location to serve and measure ads. You can turn off personalised ads in your device settings.")
        if f.get("iap") or f.get("subscription"): third.append("<strong>Google Play Billing:</strong> Purchases and subscriptions are handled by Google Play. We never see your payment details.")
        if f.get("play_games"): third.append("<strong>Google Play Games:</strong> Your Google Play Games account is used for achievements.")
        if not third: third.append("The app uses no third-party analytics or advertising services that process your data. It is distributed through Google Play, which is subject to Google's own policies.")
        if f.get("account"):
            delete = (f'<h2 id="account-deletion">Account and data deletion</h2><p>To delete your account and all data stored in the cloud, email <strong>{em}</strong> from the address you use for your account, with the subject "Account deletion – {e(a["name"])}". Requests are processed within 30 days and your account and cloud backups are permanently deleted. Data on your device is deleted when you uninstall the app. Any records we are legally required to keep are kept only for as long as required.</p>')
        else:
            delete = '<h2>Data deletion</h2><p>Because your data is stored on your device, it is deleted when you uninstall the app or clear its data.</p>'
        return f'''
<p>This policy explains what data <strong>{e(name)}</strong>, developed by {SITE["brand"]}, processes and how.</p>
<h2>Data we collect and process</h2><ul>{"".join(f"<li>{x}</li>" for x in collect)}</ul>
<p>We do not sell your data or share it with third parties except as described above.</p>
<h2>Third-party services</h2><ul>{"".join(f"<li>{x}</li>" for x in third)}</ul>
{delete}
<h2>Children</h2><p>The app is intended for a general audience. We do not knowingly collect personal data from children under 13.</p>
<h2>Security</h2><p>We take reasonable technical measures to protect your data; data sent to servers travels over encrypted connections (HTTPS).</p>
<h2>Your rights</h2><p>Under Türkiye's personal data protection law (KVKK), the GDPR where it applies, and other applicable law, you can ask to access, correct or delete your data. Email {em} with any request.</p>
<h2>Changes</h2><p>When we update this policy, the date on this page changes.</p>
<h2>Contact</h2><p>{SITE["brand"]}, Istanbul, Türkiye · <a href="mailto:{em}">{em}</a></p>'''

def fmt_date(l):
    d = datetime.date.fromisoformat(SITE["updated"])
    months_tr = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    return f"{d.day} {months_tr[d.month-1]} {d.year}" if l == "tr" else d.strftime("%B %-d, %Y")

def privacy_page(l, a):
    t = T[l]; path = p_priv(l, a["slug"])
    upd = "Son güncelleme" if l == "tr" else "Last updated"
    title = f'{t["privacy_link"]} — {a["full"][l]}'
    body = f'''<section class="band"><div class="wrap legal">
<a class="crumb" href="{rel(path, p_app(l, a["slug"]))}">← {e(a["name"])}</a>
<h1>{e(title)}</h1>
<p class="meta">{upd}: {fmt_date(l)}</p>
{privacy_sections(l, a)}
</div></section>'''
    return path, layout(l, path, title, title, body, p_priv(t["other"], a["slug"]))

def privacy_index(l):
    t = T[l]; path = p_priv_idx(l)
    links = "".join(f'<a href="{rel(path, p_priv(l, a["slug"]))}">{icon(a, path)}{e(a["full"][l])}</a>' for a in APPS)
    body = f'<section class="band"><div class="wrap legal"><h1>{t["privacy_all"]}</h1><p>{t["privacy_index_p"]}</p><div class="list-links">{links}</div></div></section>'
    return path, layout(l, path, f'{t["privacy_all"]} — {SITE["brand"]}', t["privacy_index_p"], body, p_priv_idx(t["other"]))

def downloads(l):
    t = T[l]; path = p_dl(l)
    body = f'''<section class="app-hero"><div class="wrap" style="grid-template-columns:minmax(0,1fr)"><div><span class="label">{t["platforms"]}</span><h1>{t["dl_title"]}</h1><p class="lead">{t["dl_p"]}</p></div></div></section>
<section class="band"><div class="wrap">{matrix(l, path)}<p class="muted" style="margin-top:24px">{t["dl_win_note"]}</p></div></section>'''
    return path, layout(l, path, f'{t["dl_title"]} — {SITE["brand"]}', t["dl_p"], body, p_dl(t["other"]))

def not_found():
    t = T["tr"]; te = T["en"]; path = "404.html"
    body = f'''<section class="band"><div class="wrap legal" style="text-align:center;margin-inline:auto">
<p style="font-family:var(--head);font-size:96px;font-weight:800;color:var(--cobalt-2);line-height:1">404</p>
<h1>{t["nf_h"]}</h1><p>{t["nf_p"]}</p><p lang="en">{te["nf_p"]}</p>
<p style="margin-top:28px"><a class="btn btn-ink" href="/">{t["nf_btn"]}</a></p></div></section>'''
    import re
    page = layout("tr", path, f'404 — {SITE["brand"]}', t["nf_p"], body, "en/index.html")
    # 404 any derinlikte gösterilir: göreli linkleri köke sabitle
    page = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]+)"', r'\1="/\2"', page)
    return path, page

# ---------------------------------------------------------------- BUILD
def load_shots():
    import glob
    for a in APPS:
        a["shots"] = sorted(os.path.relpath(p, ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(ROOT, "assets", "shots", a["slug"] + "-*.webp")))

def write(path, content):
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)

def main():
    load_shots()
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))
    pages = []
    for l in ("tr", "en"):
        pages.append(home(l))
        pages.append(privacy_index(l))
        pages.append(downloads(l))
        for a in APPS:
            pages.append(app_page(l, a))
            pages.append(privacy_page(l, a))
    pages.append(not_found())
    for path, content in pages:
        write(path, content)
    base = SITE["url"].rstrip("/")
    urls = "".join(f"<url><loc>{base}/{p.replace('index.html','')}</loc><lastmod>{SITE['updated']}</lastmod></url>"
                   for p, _ in pages if p != "404.html")
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    print(f"{len(pages)} sayfa üretildi -> {DIST}")

if __name__ == "__main__":
    main()
