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

Kodda hiçbir sunucu adresi ya da anahtar yok: herkes kendi Supabase sunucusunun adresini ve publishable anahtarını uygulamaya kendisi girer. Gizli anahtar (sb_secret_… ya da service_role) asla gerekmez. Biri isterse vermeyin.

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

- **Sürüm 2026.12.20d çıktı** (Alihan onayladı, 20 Aralık): `renderTasks()`'ta `data-cw` (haftalık saat) kutusu kaldırıldı; gün gün dakika kutuları (`data-cc`) hep görünür, toplam `#ctot-<id>` / `clsTot()` ile, `rCrs()` günceller (artık tüm listeyi yeniden çizmiyor, odak kalıyor). Eski `clsW` `clsW()` içinde yedek olarak sayılmaya devam ediyor. Yeni metinler `crsDaysL`, `crsClsTot` (ders bölümü zaten başka dillere çevrilmemiş). Test: `tests/course_fields.py`. Açık: rehberdeki ders sorusu (`obCrs…`) hâlâ haftalık saat soruyor; Alihan'a sorulabilir.
- **Sürüm 2026.12.20c çıktı** (Alihan onayladı, 20 Aralık): Amharca (`am`) ve Hausaca (`ha`) metinler eril tekil hitaptan cinsiyetsiz hitaba geçti: Amharcada kibar "እርስዎ" (ይችላሉ, -ዎ, düğmelerde ይጀምሩ/ያክሉ gibi kibar emir), Hausacada çoğul "ku" (kuna, -nku, kuka). Yeni çeviri yazarken bu biçimler kullanılmalı. Arapçada `-ك` yazımı iki cinsiyete de okunabildiği için değişmedi; yalnız emir kipleri (اختر، ابدأ) eril, arayüzlerde yaygın olan bu. İbranice zaten cinsiyetsiz. Bu iki dile anadili konuşan biri yine bakmalı.
- **20 Aralık, sürümsüz (ikinci hesap, yama olarak geldi): verimlilik + güvenlik turu.** Alihan'ın kuralı: güvenlik taraması işin **en sonunda**, kodun son hâli üzerinde (AI-GUIDE kural 12).
  - Önce ölçüldü: 8000 oturumla bile sekme geçişi ≤50 ms, boşta 3 ms/10 sn, çalışırken 8–12 ms/10 sn. Büyük bir hız sorunu yok.
  - **Depo dolunca veri kaybı kapandı:** `save()` `localStorage` hatasını sessizce yutuyordu (iPhone Safari'de ~5 MB). Artık `qFull()` bir kez uyarıyor (`qFullT`/`qFullP`), her kayıt IndexedDB günlük kopyasına da gidiyor, açılışta daha yeni kopya `tabMerge` ile geri alınıyor. Test: `tests/storage_full.py`.
  - `save()` artık `akis.w` (son yazma zamanı) okuyup tüm `akis.v1`'i yalnızca başka sekme daha sonra yazdıysa ayrıştırıyor (8000 oturumda 11,4 → 8,9 ms).
  - `sw.js` güncellemesi önce bütün dosyaları indiriyor, hepsi gelirse değiştiriyor; yarıda kalırsa eski kopya duruyor ve `updFail` mesajı çıkıyor (eskiden önbellek boşalıyordu). Test: `tests/offline_update.py`.
  - **Güvenlik (son tur):** eşitleme sunucusundan gelen `settings.txt` (kendi metinler) `${t(..)}` ile ham `innerHTML`'e gidiyordu; `ects`/`clsW`/`expH` ham `value="…"` içindeydi → başka birinin sunucusu (sahte cihaz bağlantısı onaylanırsa) ya da şifresiz sunucu sayfaya `data-act`'lı düğme koyabiliyordu (PoC ile doğrulandı: 5 öğe). Düzeltme: `t()` işaretli kendi metni yok sayıyor, `cleanSet` txt/k/keys'i, `cleanTasks` ders alanlarını, yeni `cleanWeek` hafta planını süzüyor, `adoptLive` molayı `cleanRun`'dan geçiriyor. `K()` her zaman `KLIM` içinde (sunucudan `sync:0` gelirse sonsuz döngü olurdu). Aktarma bağlantısı gzip'i 60 MB'ta kesiyor (önce hepsini açıp sonra bakıyordu). `okId` tırnak ve `<>&` kabul etmiyor. Oda kimliği `uid()` ile. Testler `security.py`'de (6 ve 7); eski koda karşı kırmızı.
  - Çevrilmedi (İngilizceye düşüyor): `qFullT`, `qFullP`, `updFail`.
  - Alihan “tüm önerileri uygula” dedi → **sürüm 2026.12.20b** (onaylı). Ek olarak:
    - Aktarma bağlantısı: `importJson(txt,full)`; `xferIn` `full=true` verir: görevler `cleanTasks` ile bütün alanlarıyla (AKTS, ders saati, `cls`, sabitleme), hafta `cleanWeek`, ayarlar tür kontrolüyle hepsi (+`cleanSet`). Yedek dosyası ve günlük kopya eskisi gibi (yalnız `fresh()` ayarları, hafta değişmez). Onay penceresi `xferRepl` ile neyin değişeceğini söylüyor. `cleanSet` artık `skin`/`motif` (yalnız `DECO`'daki), `fs` (90/100/115/130/150) de süzüyor; `DECO[...]` ve `SESSH` aramaları `Object.hasOwn` ile. Test: `tests/transfer.py`, `security.py` 8.
    - Uygulama olarak kur: `safKeepI` (iPhone) / `safKeepM` (Mac). Kaynak: WebKit, “7-Day Cap on All Script-Writeable Storage” (Safari kullanılan 7 gün; ana ekrana eklenen uygulamanın kendi sayacı var). Mac'te Dock'a eklenen uygulama için muafiyet doğrulanmadı, metin bunu iddia etmiyor.
    - Yeni metinler (`qFull*`, `updFail`, `safKeep*`, `xferRepl`) 23 dilde (Opus). am, ha, so, yo, zu, ku, ckb, hy'ye anadili konuşan biri bakmalı.
  - **Yapılmayan, gerekçesiyle:** Kendi alan adı önerisi geri çekildi: kullanıcı sitesine alan adı verilirse proje siteleri de aynı adrese geçer (yalıtmaz); yalnız `flowy` deposuna alt alan adı verilirse yalıtır, ama eski `github.io` adresi yönlendirildiği için kullanıcıların kayıtları eski adreste kalır. Taşıma planı olmadan yapılmamalı. Şimdilik kural: `alihanolcer.github.io` altında başka bir Pages sitesi açılmasın.
  - **Alihan'ın yapacağı:** GitHub → Settings → (Security) Advanced Security → Private vulnerability reporting → Enable (SECURITY.md buna dayanıyor).
  - **Bulunan, yapılmayan:** `inst_*`, `wz2L` gibi dizi metinler `lang/` dosyalarına giremiyor (`cleanLx` yalnız metin alıyor), bu yüzden kurulum adımları diğer dillerde İngilizce.

- **Sürüm 2026.12.20a çıktı** (Alihan onayladı, 20 Aralık): 17g'den bu yana her şey. `versions/2026.12.20a.html`, CHANGELOG'da.
- 19 Aralık akşam, sürümsüz (bu hesapta GitHub yoktu; yama olarak geldi, Alihan Mac'ten push etti):
  - **Tema seçici** Düzenle modunda Sayaç'ın en altında, kapalı `<details class="skdet">` (`#skbar`, `renderSkbar`, `data-skmode`).
  - **Düzenle düğmesi** başlıktan çıktı, sağ altta sabit (`#editbtn`, adı “Ekranı düzenle”; telefonda yalnız simge). Gizle/Göster düğmeleri 👁 / 🙈 (`EYE`, `optBtn`), title ile yazı. Düzenle'ye özgü kontroller (`.eo`, `[data-blk]`) kesik çizgi yerine hafif parlayan kenar.
  - **Her sayfada Düzenle:** `layChips()` Plan/Ölçer/Ekstra/Ayarlar'daki her `[data-blk]` bölümüne 👁 koyar (`data-act="lay-t"`, `S.settings.layout.hid`, Ekstra → Düzen ile aynı ayar). Gizli bölümler Düzenle'de soluk görünür.
  - **Oturumlar kutusu** (Ölçer): `#sessbox` kendi içinde kaydırılır, yükseklik `S.settings.sessH` (s/m/l/all, `SESSH`, `applySessH`); Düzenle'de listenin altında, Ekstra → Bloklar ve düzen'de `#sesshset`.
  - **Tema çizimi ve yakınlaştırma:** `maskDeco()` dar/yakınlaştırılmış pencerede (genişlik < 1100, tall değil) çizimi sayaç sütununun arkasında soldurur (`mask-image`). %100–200, telefon/tablet/masaüstünde 13 tema denendi.
  - **Rehber:** haftalık saatler boş başlar, öneriler yalnız placeholder (`obSug`, boş = hedef yok); Tema adımında 13 temanın hepsi + tam ekran önizleme (`OB.prev`, `ob-pv`); cihaz kutuları seçilebilir (`ob-dev`, rehber bitince `obGo` Kayıtlarım'da ilgili yeri açar); son adımda seçim yoksa Bitir kapatmaz, “Geç” var (`ob-tipskip`, ipucu kapalı).
  - **İpucu sıklığı:** `S.settings.tipN` + `tipPer` (d/w/m), `tipLog`, `tipFreqHTML()`; rehberde ve Ekstra → Çalışma araçları → İpuçları (`#tipson`).
  - **Mola tablosu:** “araştırmaya dayalı” etiketi kalktı; ipucu metni Smits 2025'te fark çıkmadığını söylüyor. (Bu, 15 dk kademesi sorusunu da yanıtlıyor: kademe “Flowy'nin eklemesi” diye yazılı kalıyor.)
  - Gece: zoom soldurması (`maskDeco`) kaldırıldı, Alihan %130'da temaların %100'deki gibi görünmesini istedi (çizim zaten fiziksel boyutta aynı kalıyor). Rehberde her tür için ayrı ad kutusu (`OB.kn`, `data-obkn`; `data-kn` Yaratıcı mod'da kullanılıyor, çakışmasın), boşsa türün adı; “Yüzüğü Mordor’a götürmek” varsayılanı “Proje” oldu (`PLAN2` eski adı göç için tutuyor). Önizlemede Dinamik görseller / Parıltı anahtarları (`ob-fx`). Cihaz adımı: “Elle eşleme” / “Otomatik eşleme: senkron”. Değişen `obWhatP` (tüm diller) ve ku/ckb'de `obN_*` çevirileri silindi, İngilizceye düşüyor; çevirmenlere yeniden sorulabilir.
  - Gece QA: regresyon artık tamamen temiz (`#ringsvg` boş aria-label → `ringA`). Düzenle'de gizli parçalar soluk değil, gri + kesik kenar + çizgili (kontrast tam). `<details>` için 👁 summary'nin içine değil önüne konuyor (`.optt.pre`, iç içe etkileşimli öğe hatası yok). Sayaç çalışırken “Ekranı düzenle” gizli (`html.running`). Düzenle'ye özgü kontroller simli (`eoSh`/`eoGl`, `.shine`). Gizli bölümler Düzenle'de kendi düzenini korur (`.uhid:not(html.edit …)`), boşken `hidden` kalır; Beraber çalış uygun değilse `hidden`.
  - Ortak not dosyası artık iCloud Drive → “AI Notları” → Alihan-icin-AI-notlari.md (iki hesap da okur/yazar).

- 19 Aralık, sürümsüz: Üst sekmeler artık kaydırınca gizlenmiyor (varsayılan; `S.settings.hdrHide` ile eski davranış, Ekstra → Bloklar ve düzen). Plan ve Ölçer'in başlık + alt sekme satırı yapışkan (`.stk`). Düzenle modunda yerinde anahtarlar: `.eo` + `data-sw` (şimdilik `prepCount`, `cancelOn`); yeni açma/kapama ayarları da böyle eklenebilir.
- 19 Aralık, sürümsüz: **Hazırlık süresi odağa sayılıyor** (`PRE0`, `preMark`, `S.settings.prepCount`, varsayılan açık). İlk adım / engel alanına yazmaya ya da ihtiyaç seçmeye başlayınca halka “Hazırlık · görev” diye sayar; Başla'ya basınca `S.run.start=PRE0`. Alanlar boşalınca sıfırlanır. Ayar: Ekstra → Çalışma araçları → Başlarken (`#prepon`).
- 19 Aralık, sürümsüz, **hata düzeltmesi**: blok sonu paneli kapanınca içindeki alanlar DOM'da kalıyordu; sonraki `showEnd` `keep` ile eski bloğun notlarını ve “Kaydedilen odak” dakikasını yeni bloğa kopyalıyordu (Alihan'da 5 sn'lik blok 51 dk + eski notla kaydedildi). Artık `keep` yalnızca aynı blok için (`#endp` `data-sid`), `closeEnd` paneli boşaltıyor, panel açıkken yeni blok başlarsa önce `closeEnd` notları kaydediyor.
- 19 Aralık, sürümsüz: **İptal et** düğmesi (`cancelRun`, `data-act="cancelrun"`): sayaç çalışırken Bitir'in yanında küçük düğme; blok kaydedilmez, 6 sn “Geri al” (`toast` undo) süreyi kaldığı yerden geri getirir. Ayar: Ekstra → Çalışma araçları → Blok bitince (`#cancelon`, `S.settings.cancelOn`, varsayılan açık).
- 19 Aralık, sürümsüz: **Blok sonu ekranında süre devam ediyor** (varsayılan açık, `S.settings.endRun`, `ENDT`). “Bitir”den sonra sayaç “Notlar · görev” diye saymaya devam eder; “Molaya başla” ya da “Molasız kapat”a basınca geçen süre bloğa eklenir (`closeEnd`), elle dakika değiştirildiyse eklenmez. Anahtar hem panelde (`#endrun`) hem Ekstra → Çalışma araçları → Blok bitince'de (`#endrunset`). Aynı yere “Not ekle” alanlarının açma/kapama kutuları kondu (`data-endf`, `OPTS`). Sonuç alanı varsayılan kapalı; örneği “1. deney: 12 koloni · quiz 8/10”.

- 17 Aralık akşam, sürümsüz (yeni kullanıcı gözüyle inceleme): molaya başlayınca telefonda halka ekran dışında kalıyordu, artık görünür yere kayıyor (`brkstart`); görev sıralama başlığındaki “Bitti” düğmesi dar ekranda sıkışıyordu (`.tchead>button{flex-shrink:0}`); rehberde “beklenen ~7.5 sa” Türkçede “7,5” yazılıyor. Alihan'a sorulacak: başlıktaki “Düzenle” ile görev listesindeki “Düzenle” yan yana iki farklı iş yapıyor (öneri: görevlerdeki “Sırala” olsun).
- Sürümsüz: **Düzenle modu** (başlıktaki `#editbtn`, `EDIT`, `setEdit`). İsteğe bağlı parçalar `data-opt` + `data-optc` ile işaretli; `OPTS` tablosu var olan ayarlara bağlı (askRate, askTired, reflect, askStep, askIf, woopOn) ve yeni `S.settings.endF` (did, learn, res, next, min; varsayılan res ve min kapalı). Kapalı parçalar düzenleme modunda soluk görünür ve “Göster” düğmesi alır. Sayaç ekranındaki bloklar (Bugün, Sonra bakarız, Beraber çalış) `blkChips()` ile aynı şekilde. Düğme Ekstra → Bloklar ve düzen'den kapatılabiliyor (`editBtn`). Kaydedilen odak değişince yeni mola önerisi soruluyor (`#endminq`).
  - Türkçe metinlerde emir kipi (“yazın”, “basın”…) “yazabilirsiniz”, “basabilirsiniz” biçimine çevrildi (`work/soft.py` mantığı: L içinde ~130 yer). Yeni metinlerde de bu dil kullanılsın; düğme etiketleri tekil kalır (“Dene”, “Görev ekle”).
- Sürümsüz (sonraki sürüme girecek): Plan'a üçüncü alt sekme **Görevler** (`#gorev`, `v-gorev`): ad, renk, sayaçta göster, “Bu bir ders”, AKTS + haftalık ders saati (`x.clsW`), gün gün ders dakikası (`x.cls`, katlı), kendi tahmini (`x.expH`, katlı). `clsW(x)` gün gün toplamı, yoksa `clsW` saatini kullanır; `expW` buna göre. Bugün sayfasından görev tablosu, Hafta'dan Dersler bölümü kaldırıldı. Rehber ders saatini artık `clsW` olarak kaydediyor (kendi tahmini olarak değil).
- **2026.12.17g yayınlandı**: rehber yeniden yazıldı (`obSteps()`: lang, hi, what, crs [Dersler seçiliyse], week, brk, look, dev, tips; Hakkında'dan açılınca hi, dev, gt). Haftalık saatler `OB.wh`, dersler `OB.crs` → görevde `course:true, ects, expH`. Geç → tek görev `tw` (`obN_gen`). İpuçları: `S.settings.tips` (1/0), `tipSeen`, `tipNow`, `tipDay`; `#sugg` kartında, blok sonu paneli açıkken gösterilmez. Aktarma bağlantısı `#al=g…` (gzip + base64url; `xferMake`/`xferIn` `window`'a bağlı çünkü blok içindeki async fonksiyonlar yukarı taşınmıyor). Blok sonu: puan üstte, notlar `#endnotes`, düğmeler altta. Pomodoro `#s-tools`'ta. “(isteğe bağlı)” etiketleri kaldırıldı, rehberde `obOpt`. Ölçer başlığı `#olcmain` (navLog), `#olcsub` Türkçe dışında “Ölçer”.
  - Bilinçli bırakılan: Ölçer'de 1 dakikanın altı saniyeyle gösteriliyor (0 dk görünmesin diye), Plan'da dakikayla.
  - GitHub depo ayarları (Website alanı, dal koruması) bu oturumdan değiştirilemiyor; Alihan'ın yapması gerekiyor.
- **2026.12.17f yayınlandı** (Alihan istedi): çok günlük kullanım simülasyonu (Playwright, saat ileri sarılarak 10 gün), her sekmede bütün güvenli düğmeler ve ayarlar denendi, metinler yapay zekâ kalıpları için tarandı (temiz), güvenlik testleri geçti. Düzeltilenler CHANGELOG'da. Dikkat: `index.html` değişince `node tools/csp.mjs` şart; bugün iki commit bunu atlayıp siteyi açılmaz hale getirdi. `git config core.hooksPath tools/hooks` artık bu klonda açık.
  - Başla düğmesi (`#ctl`) artık `#stepbox`'tan önce; `.ringbox` genişliği ekran yüksekliğine göre (`100svh - 490px`, en az 210px).
  - `useStart()`: ilk oturumun günü; `planHist` bundan önceki günleri saymıyor.
  - `route()` sekme değişince `scrollTo(0,0)`.
- 17 Aralık, sürümsüz (sonraki sürüme girecek):
  - Görünüm simgesi suluboya paleti ve fırçası oldu (`ICO.look`).
  - Tanıtım Geç ya da Bitir denmeden kapatılırsa uygulama açılınca yeniden gelir. İşaret senkronlanmaz, cihazda `localStorage['flowy.obOpen']` olarak durur.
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

## Güncelleme: 16 Aralık, beşinci tur (öbür hesap, GitHub bağlı değildi, yama olarak geldi)

**Biten (sürüm numarası verilmedi):**
- P1-9 Ayarlar'da arama: Ayarlar başlığının altında arama kutusu (`#setq`). Ayarlar ve Ekstra'daki bölüm başlıkları, `h3`, `label`, bildirim tablosu ve tema kartları taranır; "i" ipuçlarının metni de aranır. Türkçe harfler ve aksanlar fark etmez ("yazi" = "yazı"). En çok 12 sonuç. Sonuca dokununca gerekirse Ekstra'ya geçer, kapalı bölümü açar, öğeyi vurgular ve odağı ayara verir. Enter ilk sonuca gider, Esc temizler, oklarla sonuçlarda gezilir.
- Yeni metinler: `setQPh`, `setQCnt`, `setQ0`, `setQGo` (yalnız TR/EN, diğer diller İngilizceye düşer).
- "Gelişmiş" gruplaması yapılmadı: `fix()` herkes için `adv=true` yaptığı için şu an anlamsız.
- `tests/regression.py` 20/20 geçti.

**Sıradakiler:** yeni metinlerin çevirisi, GitHub Actions (P2-18), `build.mjs` (önce sor), `versions/` büyümesi.

## Güncelleme: 16 Aralık, altıncı tur (çeviri düzeni)

**Alihan'ın kalıcı kuralları (her hesap uygulasın):**
- Çeviri işinde Alihan'a hangi modelde olunduğunu hatırlat (Opus mu Sonnet mi). Zor diller Opus'la, Sonnet'in yapabildikleri Sonnet'le.
- Çeviri için `index.html`'i okuma. `node tools/l10n.mjs todo <kodlar>` ile yalnız eksik metinleri al, çevir, `merge` ile ekle.
- Gönüllü çeviri için Weblate kullanılacak (aşağıya bak).
- Bu hesap GitHub'a gönderemezse değişiklik yama (`.patch`) olarak öbür hesaba gelir. Tüm dosyayı yapıştırma, token yer.

**Biten:**
- `tools/l10n.mjs` (bağımlılık yok): `export`, `status`, `todo`, `merge`. `merge`, `{0}` yer tutucularını ve bilinmeyen anahtarları kontrol eder.
- `lang/en.json` (Weblate kaynağı) ve `lang/tr.json`: yama küçük kalsın diye eklenmedi. **Yamayı uygulayan hesap `node tools/l10n.mjs export` çalıştırıp bu iki dosyayı da commit etsin** (781 metin). Uygulama bu ikisini okumaz.
- `t()`: boş çeviri (`""`) artık eksik sayılıyor ve İngilizceye düşüyor. Weblate boş değer yazarsa ekran boş kalmasın diye.
- `TRANSLATING.md`: Weblate kurulum adımları ve az tokenli yapay zekâ akışı.

**Önemli bulgu:** Diğer 23 dil metinlerin yalnız ~%13'ünü kapsıyor (781'den ~100). Uygulamanın çoğu bu dillerde İngilizce görünüyor. Hepsini yapay zekâyla çevirmek çok token ister; Weblate bunun için.

**Alihan'ın yapacağı:** hosted.weblate.org'da projeyi açmak ve Libre planı istemek (adımlar `TRANSLATING.md`'de). Bunu Claude yapamaz, hesap gerekiyor.

**Sorulacak:** `L` sözlüğü `index.html`'in ~80 KB'ı. İleride `build.mjs` ile (P2-16) Türkçe/İngilizce metinler de ayrı dosyaya taşınabilir. Önce Alihan'a sor.

## Güncelleme: 16 Aralık, yedinci tur (sürüm 2026.12.16v)

**Biten:**
- Beşinci ve altıncı turun yaması uygulandı, şu düzeltmelerle: `l10n.mjs` yolu `fileURLToPath` ile (boşluklu/Türkçe klasör adları), `lang/tr.json` artık üretilmiyor (Weblate'te düzenlenebilir sahte bir Türkçe görünüyordu), fonksiyonlu metinlerde `undefined` çıkmıyor, `hr` anahtarı `en.json`'da, dil dosyaları 4 boşluk girintili (Weblate biçimi). `setQN` → `setQCnt` (tekil/çoğul, `N` son eki "hedefsiz" anlamına geldiği için). Arama 120 ms gecikmeli, Ekstra'ya geçişte görünümü bekliyor.
- Rehbere iki satır: eşitleme (`obG5`) ve ücretsiz/reklamsız/açık kaynak/veri toplamaz (`obG6`, yeni `free` simgesi). 23 dile çevrildi; am, ha, so, yo, zu, ku, ckb, hy anadili konuşan biri kontrol etmeli.
- Tutarlılık: Motif listesi tema adlarıyla; `mClouds/mRainbow/mStars/mLeaves` silindi. "Ekstra → Bloklar" → "Bloklar ve düzen". Kullanılmayan `advOn`, `advTip`, `secBlocks` silindi. Yeni metinlerde "Ekstra"nın adı her dilde `navExtra` ile aynı.
- `tests/regression.py` 20/20.

**Bulunan, yapılmayan:** Tema adları (`sk_*`) ve açıklamaları (`skD_*`) hiçbir dilde çevrili değil, 23 dilde İngilizce görünüyor.

**Sorulacak:** Alihan'ın "00:00 olan kısımda da … gözüksün tema ve üstte de" isteği net değil, ne kastettiği sorulacak.

## Güncelleme: 16 Aralık, sekizinci tur (sürümler 2026.12.16w–z)

**Biten:**
- Temalar baştan çizildi (`DECO` + `MID`, ayrıntı AI-GUIDE "Theme art"). Telefonda tüm ekran, her temanın kendi hareketi (`a-*` sınıfları, yalnız Hareketli tema açıkken) ve kendi parıltısı (`.gl`, yalnız Parıltı açıkken). Hareketleri azalt açıkken hiçbiri oynamaz. 13 tema telefon/bilgisayar, açık/koyu ekran görüntüsüyle kontrol edildi; hareket açıkken her tema kare kare değişiyor, kapalıyken değişmiyor (ölçüldü).
- Alihan'ın "00:00 kısmında ve üstte de görünsün" isteği: süsler telefonda üstte de görünsün demekmiş, yapıldı.
- P1-7: süs üstündeki yazılara arka plan renginde hale, ipucu satırına yarı saydam zemin.
- Tema adları ve açıklamaları (`sk_*`, `skD_*`) 23 dilde. `gunayQ` ve `ejderQ` (uzun alıntılar) hâlâ yalnız TR/EN.
- Görevler bölümü Ayarlar'dan Plan'a taşındı (Alihan istedi). `renderTasks()`, `rTasks()`. `obG3` buna göre değişti ve 23 dile çevrildi.
- P2-18: `.github/workflows/tests.yml`.
- `tests/regression.py` 20/20.

**Sıradakiler:** `build.mjs` (P2-16, önce sor), `versions/` büyümesi (P2-21, konuş), `gunayQ`/`ejderQ` çevirisi, zor dillerin (am, ha, so, yo, zu, ku, ckb, hy) anadili konuşan biri tarafından kontrolü.

- 2026.12.16za: Ayarlar/Ekstra bölümleri varsayılan kapalı (Alihan: "şu anlık gizli olsun"). `SEC_OPEN`'da yalnız Ölçer bölümleri kaldı. Üstteki simgeye basınca bölüm açılıyor. `.fb` 48 px. **Sorulacak:** hangi bölümler varsayılan açık olsun (öneri: Molalar ve Görünüm).

- 2026.12.16zb: Rehber konuları (`GTOP`, `guideT()`, `S.settings.guideT`, varsayılan eşitleme+gizlilik; metinler `gt*`, 23 dilde). Ayarlar'da Molalar ve Görünüm varsayılan açık (Alihan onayladı). Büyü kazanı. **Hata bulundu ve düzeltildi:** `DECO` içinde ejder satırının sonunda eski `buyu` ikinci kez duruyordu ve yenisini eziyordu. Hilal parıltısı `.moon` + `--mc`.

- 2026.12.16zc: Hava kuşları (`dBird`, `a-fy` tek yönlü uçuş, `a-wg` kanat), hortum (`a-tz`). `animL` → "Dinamik görseller"; hız `S.settings.animSpd` (0.4/0.7/1/1.5), `applySpd()` Web Animations API ile `#deco` içindeki tüm animasyonların `playbackRate`'ini ayarlıyor. **Kural:** `a-*` sınıfı ile SVG `transform` özniteliği aynı öğede olmasın (CSS animasyonu özniteliği eziyor); sınıfı dış `<g>`'ye, transform'u içe koy. `animSpd`, `spdVS/S/N/F` yalnız TR/EN.

- 2026.12.16zd: `inst_*` sade dille yeniden yazıldı. **Alihan'ın kuralı:** kullanıcıya giden adımlar çok bilmeyen biri için yazılsın, düğmeler yeri ve görünüşüyle anlatılsın (AI-GUIDE kural 6). DMG Mac uygulaması konuşuldu, Alihan "sonra bakalım" dedi (öneri: WKWebView sarmalayıcı, GitHub Actions macOS'ta DMG, imzasız; bildirim için köprü gerekir).

- 2026.12.16zh: `sbForgot()` (Supabase `/auth/v1/recover`, `redirect_to` = site), `sbFromLink()` `type=recovery` görünce `sbNewPw()` diyaloğu (`PUT /auth/v1/user`). Kendi sunucusunu kuran kişi Supabase'te Site URL'yi ve izinli yönlendirmeleri ayarlamış olmalı (SUPABASE.md). Yedek hatırlatması `bkRem()`, `S.settings.bkAt` (Yedek indir/kopyala günceller), `bkSnooze`. Rehber konusu `safe`. Test: gerçek bir Supabase e-postasıyla uçtan uca denenmedi, ağ taklit edilerek denendi.

## Güncelleme: 16 Aralık, dokuzuncu tur (sürüm 2026.12.16zi, güvenlik + görev kartları)

- **Güvenlik taraması yapıldı.** Kapananlar: oda XSS'i (`roomRecv` artık alanları tek tek süzüyor; `#oda=` linki başka sunucuya katılmadan önce soruyor: `RJ`), anahtar `localStorage`'dan IndexedDB'ye (`flowy-key` → `k` → `key`, extractable:false; `storedKey()` eski `akis.key`'i bir kez taşır), parola değiştirme/yeni kod için `fullKey()` şu anki parolayı ister, `sb-out` anahtarı unutur (`forgetKey()`), PBKDF2 `KIT=600000` (kilitte `it` alanı; yoksa 310000; `unlock()` yükseltir), `<meta>` CSP (connect-src yalnızca `*.supabase.co`), `wzCheck` + `sbOpenCheck()` yeni kayıtlar açıksa uyarır, `uid()` artık zaman taşımıyor.
- **Bilerek yapılmayanlar:** AES-GCM'e AAD eklenmedi, çünkü güncellenmemiş cihazlar yeni kayıtları açamazdı. Sunucu kişinin kendisinin olduğu için risk düşük. `updated` / `at` alanları şifreliyken de açık kalıyor.
- **Dikkat:** CSP yeni bir dış adres eklenirse (ör. yeni bir API) `connect-src`'ye de eklenmeli. Kilit 600.000 tura yükseltildikten sonra eski sürümdeki bir cihaz parolayı yazmak zorunda kalırsa açamaz; önce güncellemesi gerekir.
- **Görev kartları:** `#tcards`, `renderCards()`, `cardOrder()` (sabit → bugün hedefi olan → kalan). Görevde `pin` ve `hideNow`. Düzenleme modu `TCE`, gizlenenleri göster `TCH`. Sıra `S.tasks` dizisinin sırası (`tcOrder()`), her yerde geçerli. Eski `<select id="task">` gizli duruyor ve hâlâ seçili görevin kaynağı.
- **Plan → Hafta:** `data-act="wall"` seçili günün dakikalarını bütün çalışma günlerine kopyalar, geri alınabilir.
- **Saniye:** `S.settings.secs`, `fmtHM()` sonuna saniye ekler. Anahtar İnanılmaz detaylı ayarlar'ın başında.
- **Çeviri eksik:** yeni metinler (`tc*`, `wAll*`, `secs*`, `secU`, `rmAsk*`, `npCur*`, `rcNewGo`, `wzC4`, `sbOpenW`) yalnızca Türkçe ve İngilizce. Diğer diller İngilizceye düşüyor: `node tools/l10n.mjs todo <kodlar>`.
- **Bilinen, eskiden kalma test hatası:** `tests/regression.py` telefonda `#ayar` için `target-size` (Molalar → `input[name=rule][value=ratio]`). 2026.12.16zh'de de var.
- **Sırada:** Alihan bilimsel araştırma istedi (odak, motivasyon, sayaçlar, planlama, en iyi araçlar) ve bulguların Flowy'ye eklenmesini.

## Güncelleme: 16 Aralık, onuncu tur (sürüm 2026.12.16zj)

- **Kural:** sabit sayı ya da kural koyma; `KDEF`/`KLIM`'e ekle (İnanılmaz detaylı ayarlar'da görünür) ya da Alihan'a sor. Sık değiştirilecekse kuralın anlatıldığı yere de koy (ör. Molalar'daki `#crcap`). Ama ayarları kalabalıklaştırma.
- **Yeni `KDEF` anahtarları:** `brkMax`, `tipN`, `logRows`, `wOver`, `wEve`, `bkMin`, `bkDays`, `bkSnz`, `snaps`. `minBlock` varsayılanı 1 sn.
- **Oda şifrelemesi:** yeni odalarda link `#oda=<kod>&s=<sır>&u=..&k=..`. Sır (`RM.sec`) sunucuya gitmez. Mesajlar `event:'e'` olarak AES-GCM ile gider. Şifreli odada şifresiz mesajlar yok sayılır. Eski linkler (sırsız) eskisi gibi çalışır.
- **AAD:** `decO(r,k,path)` artık `r.a` olan kayıtları okuyabiliyor. Yazma `AADW=false` ile kapalı. Bütün cihazlar bu sürüme geçince bir sonraki sürümde `AADW=true` yap.
- **Şifreli kayıtlarda** açık `updated`/`at` alanı artık yazılmıyor. Yeni kilitlerde `nf:1` (parola NFC'ye çevrilir). Eski kilitlerde `keyFromPw` olduğu gibi, NFC ve NFD biçimlerini dener.
- **Test:** `regression.py`'deki telefon `#ayar` `target-size` hatası, test akışında ekranda kalan bir öğenin Molalar'daki ilk radyo düğmesini kısmen örtmesinden geliyor ("partially obscured"). Eskiden de vardı.
- **Çeviri eksik:** bu ve önceki turun yeni metinleri yalnızca Türkçe ve İngilizce.

## Güncelleme: 17 Aralık (sürüm 2026.12.17a)

- **AAD yazma açık** (`AADW=true`). Alihan cihazlarının güncel olduğunu söyledi. zj'den eski bir cihaz yeni kayıtları okuyamaz; açılınca güncellenmesi gerekir.
- **Varsayılan tema `su`**, `reflect:true` varsayılan. Simgeler (`icon-192/512`, `apple-touch-icon`), `manifest` renkleri, `theme-color` ve `og-image.png` su temasında. Simge SVG'si: `viewBox="-7 -7 54 54"`, zemin `#eef7fc`, halka izi `#d0e6f2`, yay `#2a9be0`, dalga `#34c3c0`.
- **Haftalık toplam** (`#wtot`): her `.wtr` kendi ızgarası (ad | süre, çubuk, `.wte` satırı). Beklenen süre 15 dakikaya yuvarlanıyor. `fmtHM` artık "4 sa 0 dk" yerine "4 sa" yazıyor.
- **Eşitleme:** `syncHave()` kurulum ekranının başında, "zaten başka cihazda eşitliyorum" adımlarını veriyor. Girişte `sbInHint`, bağlı ekranda `devHint`.
- **Ölçer başlığı** her dilde "Ölçer"; `#olcsub` çeviriyi gösterir (Türkçede gizli). `olcerTip` kilitli metin.
- **Kapı** `lay-door-close` ile kapanıyor.
- **Testler:** `tests/regression.py` axe'tan önce sayfanın başına dönüyor (Ayarlar'daki yapışkan simge çubuğu yüzünden yanlış "target-size" uyarısı çıkıyordu). 20/20 geçiyor.
- **Çeviri durumu:** diğer 23 dilde metinlerin yalnızca ~%20'si çevrili (çekirdek arayüz). Bu turda görev kartı metinleri (`tc*`, `wAll`) eklendi. Kalanlar İngilizceye düşüyor. Almancada 360 px ekranda "Einstellungen" sekmesi kesiliyor.
- **Sırada:** bilimsel araştırma (odak, motivasyon, sayaçlar, planlama, araçlar). Alihan kapsamı onayladı: önce sayaç türleri, sonra planlama, motivasyon, araçlar.

## Güncelleme: 17 Aralık, araştırmadan gelen özellikler (sürüm yok, yalnızca push)

Alihan, `docs/arastirma-odak-mola-planlama.md` tablosundaki 7, 2, 4 ve 6'yı onayladı. Hepsi yapıldı ve push'landı (`ef2c5d6`). Sürüm (`version.json`) henüz atlanmadı; Alihan'a sorulacak.

- **4:** "Bir engel çıkarsa…" satırı (`#ifthen`), sayaç çalışırken bir kez görünüyor.
- **2:** günün toplam odağı uzun bir ara vermeden `longAfter` (150 dk) dakikayı geçince önerilen mola `longBrk` (25 dk) oluyor; bitiş panelinde açıklama var. Üç sayı da İnanılmaz detaylı ayarlar'da.
- **7:** bitiş panelinde "Ne öğrendim, neyi anlamadım?" ve "Sonuç" alanları; kayıt, rapor ve CSV'de görünüyor.
- **6:** Plan → Bugün'de görev adının altında son 4 haftanın yapılan/planlanan oranı (en az 3 planlı gün).
- **Test:** Playwright ile telefon boyutunda dördü denendi, taşma ve hata yok; `regression.py` 20/20.
- **Çeviri:** yeni metinler yalnızca Türkçe ve İngilizce.
- **Sırada (onay bekliyor):** tablodaki 1, 3, 5, 8, 9, 10.

## Güncelleme: 17 Aralık, sürüm 2026.12.17b (araştırma tablosunun tamamı)

Alihan "onay bekleme, karar kıldıklarımızın hepsini yap, sonra sürümü çıkar" dedi. Tablodaki 10 önerinin hepsi artık uygulamada (2, 4, 6, 7 önceki turda). Ayrıntılar `AI-GUIDE.md` 5e'de.

- **1:** Molalar'da Pomodoro düzeni / Flowy düzeni düğmeleri (yalnızca mevcut ayarları değiştirir).
- **3:** Orana göre molada taban (`brkFloor` 5 dk, `brkFloorAt` 15 dk).
- **5:** Plan → Bugün'de mini WOOP (`S.settings.woop`, yalnızca bugün).
- **8:** Odada "Bugünkü hedefim" (şifreli odada sunucu görmüyor; test edildi) ve Rapor'da "Bu haftanın özetini paylaş".
- **9:** `#phonetip` (Rahatsız Etme adımları dört sistem için). Metin, "telefon masada dursa da dikkati azaltır" iddiasını kullanmıyor; o iddia tekrarlanamadı.
- **10:** Blok sonunda yorgunluk 1–5; 4–5 molayı `tiredUp` (%30) adımıyla uzatıyor.
- **Testler:** telefon ve masaüstünde, Türkçe ve İngilizcede denendi, taşma ve hata yok; `regression.py` 20/20 (WOOP'un i düğmesi summary'nin dışına alındı, iç içe etkileşimli öğe hatası vardı).
- **Çeviri:** bu iki turun ~80 yeni metni yalnızca Türkçe ve İngilizce; diğer 23 dil İngilizceye düşüyor.
- **Sırada:** Alihan'dan geri bildirim. Telefon ipucu her gün çıkıyor; rahatsız ederse varsayılanı kapalı yapmak düşünülebilir.

## Güncelleme: 17 Aralık, sürüm sonrası düzeltmeler (push, sürüm yok)

- **Telefon ipucu tamamen kaldırıldı** (Alihan gereksiz buldu): HTML, CSS, metinler, ayar. `fix()` eski `phoneTip`/`phoneDay` ayarlarını siliyor. Geri eklenmesin.
- **Ölçer'in i düğmesi** (`#olctip`) Türkçede gizli; diğer dillerde duruyor.
- **"Bir engel çıkarsa…"** varsayılan kapalı; Ayarlar → Molalar → Başlarken'deki `askif` ile açılıyor.
- Testler: iki dilde denendi, `regression.py` 20/20.

## Güncelleme: 17 Aralık, güvenlik turu 3 (push, sürüm yok)

- **CSP artık betik hash'iyle:** `'unsafe-inline'` yok. Sayfaya bir yoldan HTML sızsa bile içindeki betik ve `onerror=` gibi işleyiciler çalışmıyor (test edildi). **index.html'i her değiştirdikten sonra `node tools/csp.mjs` çalıştırılmalı**, yoksa uygulama açılmaz. CI'da `--check` var; `regression.py` gerçek CSP ile bir kontrol yapıyor, diğerleri axe için CSP'yi atlıyor (`tests/h.py`, `csp=True` parametresi).
- **Dışarıdan gelen veri temizleniyor:** yedek dosyası, eşitleme sunucusu, oda. `__proto__` anahtarları atılıyor, boyutlar sınırlı, oturum kimliğinde `/` olamıyor (sunucudaki yolları değiştirmesin), renkler yalnızca `#hex`. Kötü niyetli bir yedekle test edildi.
- **`#cihaz` eşitleme bağlantısı artık soruyor** ve sunucu adresini gösteriyor. Önceden giriş yapmamış birinin ayarlarını sessizce başka sunucuya çeviriyordu; biri ona sahte bir bağlantı gönderip hesap açtırsaydı kayıtları o sunucuya giderdi.
- **Oda bildirimleri** en fazla 5 saniyede bir (biri mesaj yağdırırsa ses ve bildirim yağmuru olmasın).
- Testler: `regression.py` 21/21, oda (t17), şifreleme (t5) ve eski kilit geçişi (t6) geçiyor.

## Güncelleme: 17 Aralık, sürüm 2026.12.17c (güvenlik turu 4, NVC, verimlilik, geliştirici araçları)

Alihan başka bir oturumun güvenlik incelemesini yapıştırdı; bulgular koda karşı doğrulandı ve düzeltildi:
- **Eski sürümler sitede yayınlanmıyor** (`_config.yml` → Jekyll `exclude`). Eskiden `…/flowy/versions/*.html` aynı adreste, aynı depolamayla ve CSP'siz çalışıyordu. Dosyalar GitHub'da duruyor.
- **Sürüm atlandı (17c)**, yoksa güvenlik düzeltmeleri önbellekteki 17b'yi kullananlara ulaşmıyordu.
- **Çeviri dosyaları temizleniyor** (`cleanLx`), CI'da `check.mjs` kontrol ediyor.
- **E-posta bağlantısıyla giriş** sormadan yalnızca bu cihaz o e-postayı istediyse; çıkışta sunucuda oturum kapanıyor.
- **Şifreleme parolası** yeni kilitlerde en az 12 karakter (`pwMin`, 8–128). **Başka sitenin çerçevesinde** Flowy çalışmıyor. **Şifresiz eski oda bağlantıları** kabul edilmiyor. CI action'ları SHA ile, axe ve playwright sürümleri sabit.
- **Kalan, Alihan'ın kararı:** GitHub'da *Private vulnerability reporting* kapalı (SECURITY.md onu anlatıyor; açılması önerildi). Ortak `alihanolcer.github.io` adresi yerine ayrı bir alan adı tüm Pages projelerinden yalıtır.

NVC: uygulama ve GitHub metinleri gözden geçirildi (gözlem, gerekçeli rica, resmi "siz"); AI-GUIDE kural 10.
Verimlilik: sayaç yalnızca değişen yazıyı yazıyor, i düğmesi etiketleri yalnızca yeni i düğmesi eklenince yenileniyor (boşta betik 29→16 ms/20 sn, çalışırken yerleşim 40→20).
Geliştirici araçları: `tools/check.mjs`, `tools/release.mjs`, `tools/hooks/pre-commit`, `package.json` betikleri, `.editorconfig`, Dependabot (action'lar), `SECURITY.md`.
Testler: `regression.py` 21/21, güvenlik (t19, t20), oda (t17), şifreleme (t5, t6).

## Güncelleme: 17 Aralık, arama, Kurmancî, araçlar bölümü, güvenlik testleri (push, sürüm yok)

- **Ekstra/Ayarlar:** Ekstra'da yeni "Çalışma araçları" bölümü (`s-tools`: ilk adım, engel, yorgunluk, odak puanı, mini WOOP `woopOn`, geçmiş oranı `histOn`). Kısayollar (`s-keys`) Ayarlar'a, Erişilebilirlik'in arkasına taşındı. Ekstra = "hiç açmasanız da Flowy aynı çalışır"; Ayarlar = Flowy'nin temel davranışı.
- **Arama:** tek `.sfind` kutusu, açık olan sayfaya taşınıyor (`placeFind`), Görünüm'deki `findOn` ile kapanıyor. Eşleşme: kelime başı, gündelik kelimeler (`SYN`: kelime → bölüm ve bazen tam ayar), Türkçe ek yumuşaması (son harfsiz deneme), yazım hatası tahmini (komşu harf değişimi 1 sayılır; 6+ harfte 2 hata) ve "“x” için sonuçlar" notu. Yeni gündelik kelime eklemek için `SYN` listesine yazın.
- **Kurmancî %100** (Claude taslağı, anadili konuşan birinin bakması iyi olur). Soranî hâlâ %19.
- **Başka oturumun güvenlik çalışması** (Alihan yapıştırdı: exploit.py, delivery.py, room_xss.py, yama). Yamanın içeriği 17c'de zaten vardı (`_config.yml`, sürüm atlama, logout, e-posta linki onayı, çeviri temizliği, parola 12). Haklı olduğu bir nokta: t5/t17/t19/t20 testleri depoda değildi. Şimdi `tests/security.py` var (oda saldırısı şifreli odaya uyarlandı, kötü yedek, sahte cihaz/e-posta/oda linkleri, çeviri, çerçeve); CI'da çalışıyor. Güncelde 13/13; 2026.12.16'ya karşı 7'si kırmızı, yani test boşuna geçmiyor.

## Güncelleme: 17 Aralık, sürümler 2026.12.17d ve 17e

- **17d:** Çalışma araçları bölümü, kısayollar Ayarlar'da, yeni arama, Kurmancî tam.
- **17e:** Soranî tam (927 metin, Claude taslağı). Kurmancî ve Soranî'ye arama metinleri de eklendi. Dar ekranda sağdan sola düzen denendi, taşma yok.
- Alihan "sormana gerek yok, devam et" dedi: kalan işler sırayla yapılıp sürüm çıkarılabilir.
- **Sırada olabilecekler:** diğer dillerin çevirisi (her biri ~%20, en kalabalık kullanıcı kitlesine göre: Arapça, Farsça, İspanyolca…), Dependabot'un action güncellemelerini (v4 → v7) birleştirmek (testleri geçti).
