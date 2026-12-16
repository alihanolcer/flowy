# Flowy: ortak çalışma ve devir dosyası

Bu dosya, Flowy üzerinde sırayla çalışan Claude oturumları (ve başka yapay zekâlar) için. **Önce "Buradan başla" bölümünü oku.** Altındaki "Geçmiş" bölümleri yalnızca bağlam içindir; oradaki "sıradakiler" listeleri eskimiş olabilir.

## Buradan başla (her oturum sonunda güncellenir)

**Son güncelleme:** 16 Aralık 2026, beşinci tur. Yayındaki sürüm: `2026.12.16u`.

### Kesin kurallar (önce bunlar)
1. **Dal düzeni:** İş `dev` dalında yapılır ve `dev`'e push edilir. `main` GitHub Pages'te yayında; siteyi ilk kez açan biri `main`'i görür. `main`'e yalnızca Alihan önizlemeye bakıp "tamam" deyince birleştirilir.
2. **Önizleme:** Alihan yeni hâli başkaları görmeden görmek istiyor. `dev`'deki `index.html`, `lang/`, `art/` ve ikonları yalnızca ona açık özel bir Claude artifact'ı olarak yayınla, linki ver. (Önizlemenin verisi gerçek Flowy verisinden ayrıdır.)
3. **Sürüm çıkarmadan önce Alihan'a sor.** `APP_VER`, `version.json`, `versions/<sürüm>.html` ve CHANGELOG ancak o "çıkar" deyince değişir. Commit'ler tek başına kimseye güncelleme çubuğu göstermez.
4. Kullanıcı verisi asla silinmez (`akis.v1`). Gizli/service_role anahtarı (`sb_secret_…`) asla istenmez. E-postayla parola sıfırlama yok. Varsayılan sunucu yok.
5. Görünür her metin `L={key:[tr,en]}` sözlüğünden geçer. Uygulama metinleri "siz" ile yazılır.
6. Alihan kısa, adım adım cevap ister; Türkçe yazar.

### Komutlar
- Commit: `git -c user.name="Alihan Ölçer" -c user.email="alihanolcer@users.noreply.github.com" commit -m "..."`
- Push: `git -c push.negotiate=true push -u origin dev` (etiket push'u engelli)
- Testler (`tests/README.md`): `python -m http.server 8765` repo kökünde, sonra `tests/` içinde `python regression.py` (20 kontrol) ve `python i18n.py` (23 dil). Chrome yolu: `CHROME=/usr/bin/google-chrome`.

### Çeviri iş akışı
- Eksikleri gör: `node tools/i18n-missing.mjs` (özet) veya `node tools/i18n-missing.mjs --lang de` (bir dilin eksikleri ve İngilizceleri).
- Ekle: `node tools/i18n-missing.mjs --dump /tmp/flowy-L.json`, sonra bir anahtar listesi (JSON) ve bir grup dosyası (`T={'de': '''satır başına bir değer'''}`) hazırla, repo kökünde `python3 tools/i18n-apply.py KEYS.json GRUP.py`. Var olan çeviriyi ezmez, `{0}` sayısını denetler. `[başlık, metin]` çiftleri `başlık || metin` diye yazılır.
- Dilleri gruplar halinde ekle, her grubu ayrı commit'le: (de es fr pt ru), (ar fa he az hy), (hi id ja ko zh), (am ha so sw yo zu), (ku ckb).
- Terimleri o dilin dosyasındaki mevcut çevirilere uydur (ör. `navExtra`, `secBlocks`, `aRm`, `rcHave`, `theme`). Her dil kendi hitap biçimini korur (çoğu "siz"; ha, yo, zu dosyaları "sen" ile başlamış).
- Bitince `tests/i18n.py`'yi çalıştır.
- Anadili konuşan birinin kontrol etmesi gereken diller: am, ha, so, yo, zu, ku, ckb, hy.

### Bu turda biten (`dev` dalında, henüz `main`'de değil)
- 23 dile eklendi: Plan, Ölçer, Ayarlar başlıkları; tema adları (`sk_*`) ve açıklamaları (`skD_*`, `gunayQ`, `ejderQ`); yeni eklenen ders/grafik, kurtarma kodu, parola değiştirme, düzen odaları, Görsel kokoşluk, tanıtım blokları metinleri (toplam 122 anahtar, dil başına ~224 anahtar).
- Ekstra girişi (`extraIntro`) değişti: "Hiçbirine dokunmasanız da Flowy aynı çalışır" yerine "Flowy'nin olasılıklarını keşfetmek isterseniz!" (Alihan istedi, TR+EN ve 23 dil).
- `tools/i18n-missing.mjs`, `tools/i18n-apply.py`, `tests/i18n.py` eklendi.

### Sıradakiler
1. Alihan önizlemeye bakınca `dev` → `main`, sonra ona sorup sürüm (öneri `2026.12.17`). Sürüm notu kısa: "Başlıklar, temalar ve yeni bölümler 23 dilde."
2. **Şu an yapılıyor: kalan bütün çeviriler (Alihan "eksikleri tamamla" dedi, `res`/`resX` dahil).** Her dil ayrı commit. Bitti: de, es, fr, pt, ru, ar, fa. Sıradaki: he, az, hy, hi, id, ja, ko, zh, sw, am, so, ha, yo, zu, ku, ckb. Bir dili bitirince `node tools/i18n-missing.mjs --lang XX` yalnız şunları göstermeli: `app`, `rcNone`, `egg`, `madeBy`, `trayTip` (bunlar bilerek İngilizce/aynı kalıyor). Biçim: `tools/i18n-apply.py DOSYA.py`, dosyada `T={'xx': '''anahtar = değer'''}`; listeler `a || b`, `res`/`resX` JSON olarak.
   Eski not: her dilde ~569 anahtar İngilizce görünüyordu (bildirim/toast metinleri, sihirbaz `wz*`, seviyeler `lv*`, odalar `rm*`, ayar ayrıntıları, "Neden böyle?" kartları `res`/`resX`). `res`/`resX` bilimsel metin; kaynaklardaki ifadeyi bozmadan çevirmek gerek, önce Alihan'a sor.
3. Eski listeden açık kalanlar: testleri GitHub Actions'ta çalıştırmak (P2-18), Ayarlar'da arama (P1-9), `build.mjs` (P2-16, önce sor), `versions/` klasörünün büyümesi (P2-21).

---

# Geçmiş

## Çalışma düzeni (Alihan için)

1. Bir hesapta çalışırken kullanım sınırı yaklaşınca Claude'a "dur, devir notunu güncelle" yazın.
2. O Claude üç şey yapar:
   - bitmiş işleri GitHub'da `dev` dalına gönderir
   - repodaki `HANDOFF.md` dosyasının "Buradan başla" bölümünü güncel duruma getirir (bitenler, yarım kalanlar, sıradakiler)
   - size kısa bir özet verir
3. Öbür hesapta yeni sohbet açıp şunu yazın: "Flowy'de çalışıyoruz. github.com/alihanolcer/flowy reposunu ekle, önce HANDOFF.md, AI-GUIDE.md ve son commit'lere bak, sonra kaldığın yerden devam et."
4. İlk seferde bu dosyayı ve inceleme talimat dosyasını da sohbete yükleyebilirsiniz. Sonrasında gerek yok, çünkü güncel not hep repoda duracak.

**Yeni hesabın sizden isteyeceği tek şey GitHub erişimidir.** Şöyle verilir:
- claude.ai'da GitHub bağlantısını açın.
- `alihanolcer/flowy` reposuna yazma izni verin.
- Claude repoyu eklerken bir onay kartı çıkarsa onaylayın.

Supabase'in herkese açık anahtarı zaten kodda var. Gizli anahtar (sb_secret_…) asla gerekmez. Biri isterse vermeyin.

**Kural:** İki hesap aynı anda çalışmasın. Biri bitirip push etmeden öbürü başlamasın, yoksa aynı dosyada çakışma olur.

## Son durumun özeti (16 Aralık 2026)

**Bu turda biten (GitHub'da, commit 2fdf0de):**
- İki sekme sorunu: İncelemenin söylediği veri kaybı eski sürümde yeniden üretildi. A sekmesinde süren blok, B sekmesinde +5'e basınca siliniyordu. Artık sekmeler birbirinin değişikliğini alıp birleştiriyor. Aynı testte süren blok da +5 de kalıyor.
- Uzun görev adı: Telefonda görev seçicisi artık ekrandan taşmıyor, sığmayan kısım "…" ile kesiliyor. Görev adına 80 karakter sınırı kondu.
- Bu iki düzeltme henüz kullanıcılara sürüm olarak çıkmadı. Kalan işler bitince tek bir sürüm olarak çıkacak.

**"Neden böyle?" için kaynaklar kontrol edildi, metin henüz değiştirilmedi:**
- Smits 2025'te 90+ dk → 15 dk kademesi yok. Çalışmanın kuralı 5, 8 ve 10 dakika.
- Göksu 2026 Flowtime'ı test etmemiş. İnceleme bu ikisinde haklı.
- İncelemede bir yanlış var: Smits'te Flowtime'da motivasyonun daha hızlı düşmesi, düzeltilmiş istatistikte anlamlı değil. Sadece Pomodoro'daki düşüş anlamlı.
- Göksu 2026 ile Biwer 2023 ruh hali konusunda çelişiyor: birinde kendi molasını seçenler daha iyi hissediyor, diğerinde daha yorgun. İkisi birlikte, dürüstçe yazılacak.

**Alihan'a sorulacak soru:** Mola tablosunda 15 dakikalık kademe kalsın ve "Flowy'nin eklemesi" diye mi yazılsın, yoksa tablo çalışmadaki gibi 5, 8, 10'a mı insin?

Merhaba Claude. Alihan Ölçer'in açık kaynak odak sayacı **Flowy** üzerinde çalışmaya devam edeceksin. Bu not önceki oturumun kaldığı yeri anlatıyor.

- Repo: https://github.com/alihanolcer/flowy (main dalı, GitHub Pages ile yayında)
- Canlı: https://alihanolcer.github.io/flowy/
- Ana dosya: `index.html`. Tek dosya, bağımlılık yok, GPL-3.0. Önce `AI-GUIDE.md` dosyasını oku.
- Ek dosya: "Flowy inceleme - Claude için talimat.md". Alihan bunu ayrıca verecek. Yapılacakların çoğu orada.

## Nasıl çalışılır

- **Dil ve ton:**
  - Alihan Türkçe yazar. Kısa, adım adım cevap ister.
  - Uygulama ve herkese açık metinler "siz" ile yazılır.
  - Her görünür metin `L={key:[tr,en]}` sözlüğünden geçer.
- **Push:** (Eskidi, güncel kural yukarıda: `dev` dalı, `main`'e ve sürüme Alihan'ın onayıyla.)
- **Sürüm çıkarma:**
  - `index.html` içindeki `APP_VER` değişir.
  - `version.json` değişir (`{"v":..., "notes":{"tr":..., "en":...}}`).
  - `versions/<sürüm>.html` kopyası eklenir.
  - İnceleme "çok sık sürüm" dediği için değişiklikleri ayrı commit'lerde topla. `APP_VER` ve `version.json`'u en sonda **bir kez** değiştir. Commit'ler tek başına kullanıcıya güncelleme çubuğu göstermez.
- **Kesin kurallar:**
  - Kullanıcı verisi asla silinmez. Anahtar `akis.v1`.
  - service_role ya da secret anahtar (`sb_secret_…`) asla istenmez ve kabul edilmez.
  - E-postayla parola sıfırlama yok.
  - Herkes kendi Supabase sunucusunu kullanır. Alihan'ın sunucusu başkalarına kapalıdır, yeni kayıtlar kapalı.
- **Test:** Headless Chrome (`/usr/bin/google-chrome`) ile Playwright ve axe-core kullan.
  - Önceki test betikleri `/tmp` altındaydı, yeni oturumda yoklar. Gerekirse yeniden yaz:
    - tanıtımdan geçme ve sayfaları gezme
    - iki sekme testi
    - uzun görev adı (390 px)
    - bütün temaların ekran görüntüsü
  - Senkron testleri için Supabase isteklerini `page.route` ile taklit et.
  - Test etmeden önce `index.html`'i bir kopyaya al ve onu aç.

## Bu oturumda bitenler (GitHub'da)

- 2026.12.16n–r:
  - tek parça tema çizimi (bilgisayarda tam ekran, telefonda altta)
  - Ölçer'de simgeli ve açılır kapanır başlıklar
  - tanıtıma blok seçimi adımı
  - Son 14 gün sütunları (dokununca o günün ayrıntısı)
  - Ayarlar ve Ekstra'nın kullanım sırasına göre dizilmesi
  - Bloklar ile Düzen'in birleşmesi
  - açık bölüm seçiminin hatırlanması
- Commit `2fdf0de` (henüz sürüm numarası verilmedi):
  - **P0-1:** İki sekme açıkken veriler birbirini eziyordu. Bu sorun eski sürümde yeniden üretildi ve düzeltildi. Çözüm: `storage` olayı, `tabMerge()` ve her yazmada `S.wAt` damgası. Oturumlar id ile birleşiyor, süren blok için en yeni `liveAt` kazanıyor.
  - **P0-2:** Uzun görev adı telefonda görev seçicisini bozuyordu, düzeltildi. Görev adına `maxlength=80` eklendi.

## Kalanlar, sırayla

1. **P0-3, "Neden böyle?" bilim düzeltmeleri.** Kaynakları kontrol ettim, sonuçlar şunlar:
   - Smits ve ark. 2025 (doi:10.3390/bs15070861):
     - n=94, %93 kadın psikoloji öğrencisi, tek oturum.
     - Flowtime kuralında yalnız 3 kademe var: ≤25 dk → 5, 25–50 dk → 8, >50 dk → 10 dk mola. **90+ → 15 kademesi çalışmada yok.**
     - Görev tamamlama, akış ve üretkenlikte fark yok.
     - Pomodoro'da motivasyon daha hızlı düştü. Flowtime'da da düşüş eğilimi var ama Bonferroni düzeltmesinden sonra anlamlı değil (p=.118). Pomodoro'da yorgunluk daha hızlı arttı.
     - İncelemedeki "Flowtime p=.039" bilgisi düzeltilmemiş değer. Düzeltilmiş hali anlamlı değil.
   - Göksu, Wiradhany ve de Bruin 2026 (doi:10.3390/bs16071158):
     - n=176. 12 dk okuma / 3 dk mola ile kendi seçtiği mola karşılaştırılmış. **Flowtime koşulu yok.**
     - Test puanlarında ve yorgunlukta fark yok.
     - Kendi molasını seçenlerde ruh hali daha iyi: enerji, konsantrasyon, motivasyon daha yüksek, dağınıklık daha düşük.
   - Biwer ve ark. 2023 (doi:10.1111/bjep.12593):
     - Kendi molasını seçenler daha yorgun ve dağınıktı, konsantrasyonları ve motivasyonları daha düşüktü.
     - Sistematik molalarda görev tamamlama aynıydı, süre daha kısaydı.
     - Bu, Göksu 2026 ile çelişen karşıt kanıt. İkisi birlikte, dürüstçe yazılmalı.
   - Gollwitzer ve Sheeran 2006: meta-analizde d≈0.65 (orta-büyük). "Orta düzeyde" ifadesini buna göre düzelt.
   - Iqbal ve Bailey'e yılı ekle (2008, doi:10.1145/1357054.1357070).
   - Google Scholar linklerini DOI linkleriyle değiştir. DOI'ler talimat dosyasındaki tabloda.
   - Yapılacaklar:
     - `res` metinlerini (TR+EN) düzelt.
     - `ruleTableTip` ve `obR_table` metinlerini düzelt: ya tablo 5/8/10 olsun, ya da 15 dk kademesi "Flowy'nin eklemesi" diye yazılsın. Alihan'a sor. Mevcut `rule:'table'` ayarı bozulmamalı.
     - `obR_ratio` ve `ruleRatio` içindeki "önerilen" kelimesini "varsayılan" yap.
2. **P0-4, eski sunucu yolu.** `index.html`'de eski `flowy.sb` oturumu olanları otomatik olarak Alihan'ın Supabase projesine bağlayan bir yol var. Bu, "ortak sunucu yok" vaadiyle çelişiyor. Önce Alihan'a sor: bu yolu kullanan kimse kaldı mı? Sonra kaldır ya da bir kez görünen bir taşıma bildirimi göster. AI-GUIDE'ı da güncelle.
3. **P0-5, tanıtım metni.** `obHoursP` "eşit dağılır" diyor, ama dağılım görev türüne göre ağırlıklı. Metni düzelt. "Günlük işler" seçilince görev adı "Bulaşık dağı" olmasın.
4. **Plan'daki Dersler/ECTS ve "Haftalık toplam".** Alihan bunları anlamadı ve kötü buluyor: tek ECTS kutusu var, geri kalan alanlar boş duruyor. Baştan sadeleştir. Onaylanan fikirler:
   - ders eklenince aynı adla bir görev oluşsun ve haftalık hedef beklenen süreden önerilsin
   - Ölçer'de ders başına bu hafta gerçek süre ile beklenen süre yan yana görünsün
   - dönem sonunda ders başına toplam emek özeti
5. **Ölçer'e iki grafik (onaylandı).**
   - son 12 haftanın odak toplamı, plan çizgisiyle
   - takvim gibi ay görünümü: ne kadar çalışıldıysa o kadar koyu
   - "En iyi haftanız" gibi kıyas cümlesi yazma.
6. **P1 ve P2 maddeleri** (talimat dosyasındaki gibi). Flowy'nin ruhuna ters olanlar için önce sor. Notlar:
   - Madde 9'daki Bloklar ve Düzen birleşmesi zaten yapıldı.
   - Son 14 gün sütunlarının telefondaki dokunma hedefi (madde 10) hâlâ dar. 7 gün göster ya da yatay kaydırma kullan.
7. **En son:** tek bir sürüm çıkar ve kısa notunu yaz.

## Bekleyen başka konular

- Companion'lar beklemede (Alihan sonra ekleyecek).
- Gece ve Rüzgâr temalarının çizimleri sade kaldı.
- Eski Claude artifact kopyası (slug b397c48a-…) güncel değil. Ana sürüm GitHub'daki.

## Konuşmanın geçmişi

Tam kelimesi kelimesine döküm yok. Konuşma çok uzadığı için önceki kısımlar otomatik olarak özetlendi ve ham metin artık Claude'un elinde değil. Aşağıdaki özet ve commit listesi yapılanların tamamını kapsıyor.

**Önceki oturumlardan:**
- Flowy, Alihan'ın kendi ihtiyacından çıkan, sayan (count-up) bir odak sayacı. Özellikleri:
  - Flowtime tarzı molalar
  - görevler, plan ve Ölçer
  - Supabase ile yalnızca kendi sunucuna senkron, uçtan uca şifreleme (kurtarma kodu, parola değiştirme)
  - beraber çalışma odaları
  - günlük yedekler, sormadan güncellenmeme
  - 23 dil, erişilebilirlik ayarları
  - 12 tema ve "Görsel kokoşluk" (hareket ve parıltı)
  - "Neden böyle?" kanıt kartları
- Alihan'ın ilkeleri:
  - başkasının verisine asla erişilmez
  - herkes kendi sunucusunu ve kotasını kullanır
  - gizli anahtar alınmaz
  - e-postayla parola sıfırlama yok
  - kullanıcı verisi silinmez
- Companion'lar (Anka kuşu vb.) beklemeye alındı.

**Bu oturumda:**
- Tanıtıma ana ekran blokları ve okuma kolaylığı adımı eklendi.
- Son 14 gün listesi sade sütunlara çevrildi. Dokununca o günün süresi ve planı yazıyor.
- Temalar Plan ve Ölçer'de soluk görünüyor, Ayarlar ve Ekstra'da yok.
- Dört köşeli tema çizimi yerine tek parça çizime geçildi: bilgisayarda tam ekran, telefonda altta. Telefonda kaydırırken atlama düzeltildi.
- Ölçer'e simgeli, açılır kapanır başlıklar geldi. Simgeler sekme simgelerinden ayrıştırıldı.
- Bölümlerin açık/kapalı durumu hatırlanıyor. Önemli olanlar açık başlıyor.
- Bloklar ile Düzen birleşti. Görsel kokoşluk İnanılmaz ayarların üstüne alındı.
- Ayarlar ve Ekstra kullanım sırasına göre dizildi.
- Başka bir Claude'un ilk incelemesindeki sorunların çoğunun eski artifact kopyasından geldiği görüldü. Ana sürümde bu sorunlar yoktu.
- İkinci, ayrıntılı inceleme dosyası (P0/P1/P2) üzerinde çalışılmaya başlandı.

**Commit listesi (15–16 Aralık):**
- 2fdf0de P0: merge state across open tabs instead of overwriting; keep long task names on screen
- 8e4de70 2026.12.16r: tappable 14-day columns with day details
- 11e9d66 2026.12.16q: order Settings and Extras sections by use
- ce2ba49 2026.12.16p: merge Blocks+Layout, reorder Extras, distinct Progress icons, open records by default
- e895340 2026.12.16o: keep theme art still while scrolling on phones
- eb08fb4 2026.12.16n: one-piece theme art, Progress headings, intro blocks step, compact 14 days
- 7d1896e Folding sections on all screen sizes
- b498647 Eye candy section in Extras for motion and glow
- 7a43951 Theme art in the four screen corners so panels don't hide it
- 2dd321e Richer Science and Magic themes, see-through timer panels
- 7c8e1ca Theme decorations fit phone screens, breathing glow
- 8d0e31b Research details, optional moving and glowing themes, Layout rooms with a hidden door, folding settings on phones
- add234c Recovery code and passphrase change for encryption, level cards accessibility fix
- 9bb216d Connect another device with a link that carries the server address
- 59f07b6 Changeable shortcuts, start over with a new passphrase, clickable level cards
- fa5fe1e Formal you everywhere, break default focus ÷ 5, clearer week chart and course tables, screen reader and number fixes, first step, later list and quick fix on by default
- 4a4cfd8 About: formal you, clearer needs
- 79b9118 About: feeling cared about
- 1324880 Simpler main screen with Blocks, accessibility settings, daily backups, ask-first updates, room sharing choices, needs and feelings notes, 8 themes, 23 languages, contributing docs
- 817e7cb No shared server: own-server setup wizard, room links carry their server, nav icon alignment, About purpose
- 9607c05 Rename sync level
- daeb95d New tabs: Timer, Plan, Progress, Extras, Settings; English review
- 91cf95f Very detailed settings, data levels explainer, balanced README
- 5320e54 Study together rooms, Devices section per OS, header on scroll up, editable park button
- 4597301 Smaller font, faster totals, older-browser colors, own Supabase server option, rename modes
- 5040643 Difficulty modes (carry-over), install to home screen, offline download
- 695db6c Send the page address as the email confirmation redirect
- c05c31d Tooltips always on top, compact plan on phones, clearer 14-day chart, cleaner end-of-block
- bcd89b6 Ölçer, powered.
- c7e3499 Keep just one quiet easter egg
- 70643ef Plainer defaults and README
- bac3f83 Keep a single, quiet easter egg
- c2aafe2 Funny default tasks, chores and hobby in setup

## Güncelleme: 16 Aralık, ikinci tur (Opus)

**Biten (commit'ler GitHub'da, sürüm numarası henüz verilmedi):**
- P0-3: "Neden böyle?" düzeltildi.
  - Smits kademesi doğru yazıldı. 15 dk kademesi korundu ama "Flowy'nin eklemesi" diye etiketlendi, böylece mevcut ayarlar bozulmadı.
  - Göksu'nun yöntemi düzeltildi.
  - Biwer karşıt kanıt kartı eklendi.
  - Etki büyüklükleri eklendi (d ≈ 0,65 ve 0,40).
  - Bağlantılar DOI'ye çevrildi.
  - "Önerilen ÷5" yerine "varsayılan" yazıldı.
- P0-5: `obHoursP` metni dürüstleşti. "Bulaşık dağı" adı bilerek seçilmiş bir şaka adı, Alihan'a sorulacak.
- Plan / Dersler yeniden tasarlandı:
  - "Haftalık toplam" artık çubuklu bir liste. Derslerde beklenen süre ince bir çizgiyle görünüyor ve "Planı tamamla" düğmesi var (geri alınabilir).
  - Dersler kart olarak görünüyor; her kartta hesabın düz bir cümleyle açıklaması var.
  - Var olan bir görev ders yapılabiliyor.
  - "Ders değil" düğmesi görevi silmiyor.
  - Halka açıklamasındaki "Ders" etiketi "Derste (sınıfta)" oldu.
- Ölçer:
  - "Dersler" bloğu: bu hafta / beklenen ve toplam.
  - "Zaman içinde" bloğu: son 12 hafta sütunları ve ay takvimi (dokununca ayrıntı). Kıyas cümlesi yok.
  - Telefonda grafik sütunları en az 26 px genişlikte ve yana kaydırılabiliyor (P1-10'un 14 gün kısmı).
- P1-6: Bitir'den sonra önerilen mola ve "Molaya başla" kartın en üstünde. Kart görünüme kayıyor ve odak başlığa gidiyor.

**Alihan'a sorulacaklar:**
1. P0-4: Alihan'ın Supabase projesini kendisinden başka kullanan var mı? Yoksa eski `flowy.sb` geçiş yolu (index.html'de `location.hostname==='alihanolcer.github.io'` satırı) kaldırılabilir. Varsa bir kez görünen bir taşıma bildirimi eklenecek.
2. "Günlük işler" seçilince görev adı "Bulaşık dağı" mı kalsın?
3. P1-8 terimler:
   - "Sonra bakarız", "Park et" ve "Park edilen düşünceler" için tek ad ne olsun?
   - "Beraber" mi "Birlikte" mi?
   - Sekmenin adı Ölçer mi İlerleme mi?

**Sonnet için uygun, sıradaki işler:**
- P1-15: "Puanı hiç sorma" ayarı. Uç ekranında puanlama gizlenir, varsayılanı açık.
- P1-14: Bildirimler bölümüne telefonda gecikme uyarısı cümlesi (TR+EN).
- P1-11:
  - Yüzdeleri `Intl.NumberFormat(loc(),{style:'percent'})` ile yaz ("%26").
  - Dil değişince adı hiç değişmemiş varsayılan görevleri `DEF_EN` adlarına geçir.
- P1-10: %150 yazı boyutunda 390 px'te halka taşıyor. Halka genişliği `min(80vw, …)` olsun.
- P1-12: Halkaya duruma göre değişen bir `aria-label` ve altına kısa bir açıklama.
- P2-20:
  - favicon, `meta description`, OG etiketleri
  - yedek dosyasının adı `flowy-yedek-…` olsun, eski adlar yine içe alınsın
  - onboarding diyaloğuna `aria-labelledby`
  - "4 kısa soru" ile nokta sayısının tutarlılığı
- P2-19: AI-GUIDE.md güncellemesi.
- P2-22: CHANGELOG.md.
- P2-23: README'nin başına ekran görüntüsü ve üç satırlık özet.
- Issue şablonlarında "sen" yerine "siz".
- En son: tek sürüm çıkar.
  - `APP_VER` önerisi `2026.12.17`.
  - `version.json` notu kısa olsun.
  - `versions/` kopyası eklenecek.

**Daha büyük, Opus'a kalan işler:**
- P1-9: Ayarlar sayfasına arama kutusu ve "Gelişmiş" gruplaması.
- P1-7: Tema süslemeleri panel dışındaki metinlerin okunmasını zorlaştırıyor.
- P2-16: Kaynağı modüllere bölüp tek dosyaya birleştiren bir build adımı (`build.mjs`).
- P2-18: Playwright testleri ve CI.

## Güncelleme: 16 Aralık, üçüncü tur (öbür hesap, Opus)

**Önceki turun soruları cevaplandı ve uygulandı (commit cd4959a):** eski otomatik sunucu yolu kaldırıldı, "Bulaşık dağı" kaldı, adlar "Sonra bakarız" ve "Beraber çalış" oldu, sekme "Ölçer" olarak kaldı.

**Bu turda biten, "Sonnet için" listesinin tamamı ve sürüm 2026.12.16s:**
- P1-15: Ayarlar → Molalar → "Blok bitince → Odak puanını sor" (`S.settings.askRate`, varsayılan açık).
- P1-14: Bildirimler bölümünde telefonda gecikme cümlesi (`notifDelay`).
- P1-11: `pct()` ile yüzdeler (TR "%25", EN "25%"). Dil değişince adı değişmemiş varsayılan görevler yeni dile geçiyor (`defNames()`, `renameDefaults()`).
- P1-10: %150 yazıda halka (`--z` ile `calc(82vw / var(--z))`) ve telefonda üst menü tek satır.
- P1-12: Halkanın altında ve `aria-label`'ında ne gösterdiği yazıyor (`ringCap()`).
- P2-20: favicon, `meta description`, OG/Twitter etiketleri ve `og-image.png`; yedek adları `flowy-yedek-…` / `flowy-kayitlar-…`; tanıtım diyaloğunda `aria-labelledby`; noktalar yalnızca 4 soru adımında.
- Ek: "Mola bitti" bandının kontrastı düzeltildi (axe hatasıydı, eskiden de vardı). İngilizcede kalan "park" ifadeleri "Later" oldu.
- P2-19 AI-GUIDE.md, P2-22 CHANGELOG.md, P2-23 README başı (özet + `docs/` ekran görüntüleri), issue şablonları "siz".
- `tests/regression.py`: Playwright + axe duman testleri (20 kontrol, hepsi geçti). Nasıl çalıştırılacağı `tests/README.md`'de. Artık test betikleri kaybolmuyor.

**Sıradakiler (daha büyük işler):**
1. P2-18: `tests/regression.py`'yi GitHub Actions'ta her push/PR'da çalıştır.
2. P1-7: Tema süslemeleri panel dışındaki metinlerin (ipucu satırı, halka açıklaması, Ölçer başlıkları) okunmasını zorlaştırıyor.
3. P1-9: Ayarlar'a arama kutusu ve "Gelişmiş" gruplaması.
4. P2-16: Kaynağı modüllere bölüp tek dosyaya birleştiren `build.mjs` (önce Alihan'a sor, büyük değişiklik).
5. P2-21: `versions/` klasörü büyüyor (her sürüm ~370 KB). Etiket push'u engelli olduğu için Releases şimdilik zor; Alihan'la konuş.
6. Telefonda Almanca gibi uzun dillerde üst menü yazıları "…" ile kısalıyor (tek satır uğruna). Alihan şimdilik yalnız simgeli menü istemiyor. İleride örnek olarak gösterilebilir, ama sormadan yapma.

## Güncelleme: 16 Aralık, dördüncü tur (sürüm 2026.12.16t)

**Biten:**
- Öbür hesabın yaması uygulandı. Yanlışlıkla gelen `.pyc` dosyası çıkarıldı, `.gitignore` eklendi.
- Tıklama, ayar, dil (TR/EN/AR/DE) ve tema turları yapıldı. Bulunanlar düzeltildi, ayrıntılar CHANGELOG'da (2026.12.16t).
- Ejderhalar teması eklendi. Görseller `art/ejder/*.webp` altında: kamu malı eserlerden üretilmiş mürekkep katmanları.
- Her temanın altına kısa bir açıklama eklendi (`skD_*`).
- Sade sayaç ekranı.
- Ölçer'de son 10 oturum gösteriliyor.
- Çeviri taraması yapıldı. Emin olunamayan diller: am, ha, so, yo, zu, ku, ckb, hy. Bunları anadili konuşan biri kontrol etmeli. Hausa ve Yoruba tutarlılık için oldukları gibi bırakıldı.

**Alihan'ın kararları:**
- Mola tablosundaki 15 dk kademesi kalıyor (etiketli).
- "Bulaşık dağı" kalıyor.
- Adlar: "Sonra bakarız", "Beraber çalış", "Ölçer".
- Kendi sunucusunu kullanan başka kimse yok, eski yol kaldırıldı.

**Sıradakiler:**
- Yeni metinlerin diğer dillere çevrilmesi: `rc*`, `skD_*`, kurs ve grafik metinleri.
- Testlerin GitHub Actions'ta çalışması (P2-18).
- Ayarlar'da arama (P1-9).
- `build.mjs` (P2-16, önce Alihan'a sor).
- `versions/` klasörünün büyümesi (P2-21).
