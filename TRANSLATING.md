# Çeviri · Translating

## Türkçe

Flowy'nin metinleri `index.html` içindeki `L` sözlüğünde Türkçe ve İngilizce olarak durur. Diğer diller `lang/<kod>.json` dosyalarındadır. Eksik bir metin İngilizce görünür.

`lang/en.json` çevirmenler için kaynaktır. `L`'den üretildiği için elle yapılan değişiklikler bir sonraki üretimde kaybolur:

```sh
node tools/l10n.mjs export    # L değişince lang/en.json'u yeniler
node tools/l10n.mjs status    # hangi dil yüzde kaç çevrilmiş
```

### Gönüllüler: Weblate

Flowy, açık kaynak projelere ücretsiz olan Hosted Weblate'te çevrilecek. Proje açılınca bağlantısı buraya eklenecek. Oraya kadar `lang/` dosyalarını düzenleyip çekme isteği (pull request) gönderebilirsiniz.

Proje sahibinin kurulum adımları:
1. https://hosted.weblate.org adresinde GitHub hesabıyla giriş yapın, "Add new translation project" deyin. Proje herkese açık ve özgür lisanslı olmalı (Flowy GPL-3.0).
2. Bileşen (component) ayarları:
   - Kaynak: `https://github.com/alihanolcer/flowy`, dal `main`
   - Dosya biçimi: **JSON file**
   - Dosya maskesi: `lang/*.json`
   - Tek dilli taban dosya (monolingual base): `lang/en.json`
   - Kaynak dil: English
3. Weblate'in değişiklikleri depoya geri yazması için ya Weblate'e yazma izni verin ya da "push" ayarını çekme isteği (GitHub pull request) olarak seçin. İkincisi daha güvenli.
4. Projeyi kurduktan sonra ücretsiz **Libre** planını isteyin.

Türkçe yalnız `index.html` içinde yaşar, `lang/` klasöründe Türkçe dosya yoktur. Weblate'te Türkçe çeviri eklenirse uygulamaya ulaşmaz, o yüzden eklemenize gerek yok.

### Yapay zekâ ile çeviri (az token)

`index.html`'i yapay zekâya vermeyin. Yalnız eksik metinleri verin:

```sh
node tools/l10n.mjs todo de,fr > eksik.json   # yalnız eksik metinler, İngilizce kaynaklarıyla
```

Yapay zekâdan aynı biçimde (`{"de":{"anahtar":"çeviri"}}`) dönmesini isteyin, sonra:

```sh
node tools/l10n.mjs merge ceviri.json    # {0} yer tutucularını kontrol ederek ekler
```

Zor diller (am, ha, so, yo, zu, ku, ckb, hy gibi) için daha güçlü bir model kullanın, diğerleri için daha hafif bir model yeter. Emin olunmayan çevirilere anadili konuşan biri bakarsa çok iyi olur.

## English

Flowy's texts live in the `L` dictionary in `index.html` (Turkish and English). Other languages are in `lang/<code>.json`; anything missing shows in English.

`lang/en.json` is the source for translators. It is generated from `L` with `node tools/l10n.mjs export`, so changes made by hand are lost the next time it is generated. `node tools/l10n.mjs status` shows how much of each language is done.

**Volunteers:** Flowy will be translated on Hosted Weblate (free for open-source projects). The link will be added here. Until then, edit the files in `lang/` and send a pull request.

**Setup for the owner (Weblate):** sign in at hosted.weblate.org with GitHub, add a project, then a component with: repository `https://github.com/alihanolcer/flowy`, branch `main`, file format *JSON file*, file mask `lang/*.json`, monolingual base `lang/en.json`, source language English. Let Weblate push through GitHub pull requests. Then ask for the free Libre plan.

**With an AI (few tokens):** never give it `index.html`. Run `node tools/l10n.mjs todo de,fr`, give it that small JSON, ask for the same shape back (`{"de":{"key":"text"}}`), then run `node tools/l10n.mjs merge file.json`; it checks `{0}` placeholders. Use a stronger model for harder languages.
