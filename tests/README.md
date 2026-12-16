# Testler · Tests

Playwright (Python) ve axe-core ile duman testleri. · Smoke tests with Playwright (Python) and axe-core.

```sh
pip install playwright && python -m playwright install chromium
npm i axe-core@4            # node_modules/axe-core/axe.min.js
python -m http.server 8765  # repo kökünde · in the repo root
cd tests && AXE=../node_modules/axe-core/axe.min.js python regression.py
```

Ortam değişkenleri · Environment: `FURL` (adres, varsayılan `http://localhost:8765/`), `CHROME` (Chrome yolu, isteğe bağlı), `AXE`, `SHOTS`.

Kapsananlar · Covered: tanıtım etiketi ve noktalar, odak/bölünme/yenileme/mola akışı, 5 sekmede telefon genişliği ve axe (açık + koyu), iki sekme birleştirme, yedek dosya adı, uzun görev adı. · onboarding label and dots, focus/pause/reload/break flow, phone width and axe on 5 tabs (light + dark), two-tab merge, backup file name, long task name.

GitHub Actions bu testleri her push ve çekme isteğinde çalıştırır (`.github/workflows/tests.yml`). · GitHub Actions runs these tests on every push and pull request (`.github/workflows/tests.yml`).
