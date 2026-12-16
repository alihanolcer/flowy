# Testler · Tests

Playwright (Python) ve axe-core ile duman testleri. · Smoke tests with Playwright (Python) and axe-core.

```sh
pip install playwright && python -m playwright install chromium
npm i axe-core@4            # node_modules/axe-core/axe.min.js
python -m http.server 8765  # repo kökünde · in the repo root
cd tests && AXE=../node_modules/axe-core/axe.min.js python regression.py
python i18n.py              # 23 dil · every language file
```

Ortam değişkenleri · Environment: `FURL` (adres, varsayılan `http://localhost:8765/`), `CHROME` (Chrome yolu, isteğe bağlı), `AXE`, `SHOTS`.

Kapsananlar · Covered: tanıtım etiketi ve noktalar, odak/bölünme/yenileme/mola akışı, 5 sekmede telefon genişliği ve axe (açık + koyu), iki sekme birleştirme, yedek dosya adı, uzun görev adı. · onboarding label and dots, focus/pause/reload/break flow, phone width and axe on 5 tabs (light + dark), two-tab merge, backup file name, long task name.

`i18n.py`: her dilde Plan, Ölçer, Ekstra ve Ayarlar'da dil dosyasında olup İngilizce kalan metin, 390 px'te taşma, yazı yönü (RTL), tema adı ve açıklaması, konsol hatası. · per language: texts that the file has but still show English, overflow at 390 px, text direction, theme name and description, console errors.
