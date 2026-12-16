# Flowy: ortak çalışma ve devir dosyası

Bu dosya iki Claude hesabının sırayla Flowy üzerinde çalışması için hazırlandı. Repoda `HANDOFF.md` olarak da duruyor. Her oturum bitince güncellenir.

## Çalışma düzeni (Alihan için)

1. Bir hesapta çalışırken kullanım sınırı yaklaşınca Claude'a "dur, devir notunu güncelle" yazın.
2. O Claude üç şey yapar:
   - bitmiş işleri GitHub'a gönderir
   - repodaki `HANDOFF.md` dosyasını güncel duruma getirir (bitenler, yarım kalanlar, sıradakiler)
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
- **Push:** GitHub'a sormadan push edebilirsin. Commit komutu:
  `git -c user.name="Alihan Ölçer" -c user.email="alihanolcer@users.noreply.github.com" commit -m "..."`
  ardından `git -c push.negotiate=true push origin main`. Etiket (tag) push'u engelli.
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
