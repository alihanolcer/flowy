# Değişiklikler · Changelog

Her sürüm `versions/` klasöründe tek dosya olarak da durur. · Every version is also kept as a single file in `versions/`.

## 2026.12.20d
- Plan → Görevler: "Haftada derste (saat)" kutusu kaldırıldı (gün gün dakika yazılınca kilitleniyordu). Ders saatleri gün gün dakika olarak yazılıyor, kutular hep açık, haftalık toplam altında görünüyor; eski haftalık saat bilgisi kaybolmuyor. · Plan → Tasks: the "In class per week (hours)" box is gone (it locked once days were filled). Class time is entered per day in minutes, the boxes are always open and the weekly total shows below them; an earlier weekly-hours value still counts.

## 2026.12.20c
- Amharca ve Hausaca metinler erkeğe hitap ediyordu (Amharca "ትችላለህ", Hausaca "ka"). Artık Amharcada kibar "እርስዎ" biçimi (düğmeler dahil), Hausacada çoğul "ku" kullanılıyor. · Amharic and Hausa texts addressed the reader as male (Amharic "ትችላለህ", Hausa "ka"). They now use the polite "እርስዎ" form in Amharic (buttons included) and the plural "ku" in Hausa.

## 2026.12.20b
- Güvenlik: eşitleme sunucusundan gelen kendi metinler, sayılar, ders alanları ve haftalık plan artık sayfaya işaretleme (HTML) ekleyemiyor ve sınırlarının dışına çıkamıyor; aktarma bağlantısı açılırken 60 MB'ta duruyor; tanınmayan tema ve yazı boyutu değerleri yok sayılıyor. · Security: own texts, numbers, course fields and the week plan from a sync server can no longer add markup to the page or leave their limits; a transfer link stops unpacking at 60 MB; unknown theme and text-size values are ignored.
- Tarayıcının kayıt alanı dolunca bir kez uyarı çıkıyor, değişiklikler günlük kopyaya yazılıyor ve bir sonraki açılışta geri geliyor (eskiden sessizce kayboluyordu). · When the browser's storage is full, a message shows once, changes go to the daily copy and come back at the next start (they used to be lost without a word).
- Güncelleme önce bütün dosyaları indiriyor; bağlantı yarıda koparsa şimdiki sürüm olduğu gibi çalışıyor. · An update downloads every file first; if the connection drops halfway, this version keeps working as it is.
- Aktarma bağlantısı dersleri (AKTS, ders saati), sabitlenen görevleri, haftalık planı ve ayarları da taşıyor; açarken bunların da değişeceğini söylüyor. · The transfer link also carries courses (ECTS, class hours), pinned tasks, the week plan and settings, and says so before importing.
- Uygulama olarak kur: Safari'nin, 7 gün açılmayan sitelerin kayıtlarını silebildiği ve ana ekrana eklenen Flowy'nin bundan etkilenmediği yazıyor. · Install as an app: explains that Safari can delete the data of a site that isn't opened for 7 days, and that Flowy added to the Home Screen isn't affected.
- Yeni metinler 23 dilde. Kaydetme büyük kayıtlarda biraz daha hızlı. · New texts in all 23 languages. Saving is a little faster with large records.

## 2026.12.20a
- “Ekranı düzenle” sağ altta (sayaç çalışırken gizli). Açınca her sayfada bölümlerin yanında 👁 / 🙈 çıkıyor; gizlediğiniz bölüm düzenleme sırasında gri ve kesik kenarlı görünüyor, “Bitti”den sonra kayboluyor. Düzenlemeye özgü kontrollerin kenarı parlıyor. Aynı ayarlar Ekstra'da da duruyor. · “Customize” sits at the bottom right (hidden while the timer runs). It puts 👁 / 🙈 next to the sections on every page; a hidden section shows grey with a dashed edge while editing and disappears after “Done”. Edit-only controls have a glowing edge. The same settings are also in Extra.
- Sayaç ekranında, düzenleme açıkken küçük “Tema” düğmesi: temalar, Sistem / Açık / Koyu, Dinamik görseller ve Parıltı. · On the Timer screen, while editing, a small “Theme” control: themes, System / Light / Dark, Dynamic visuals and Glow.
- Bitir'den sonra süre, “Molaya başla” ya da “Molasız kapat”a kadar sayıyor (kapatılabilir). Blok sürerken “İptal et”: blok kaydedilmez, 6 saniye “Geri al” ile döner. Başlangıç alanlarını doldururken geçen süre odağa sayılıyor (kapatılabilir). · After Done the time keeps counting until “Start break” or “Close without break” (can be turned off). “Cancel” while a block runs: nothing is saved, “Undo” brings it back for 6 seconds. Time spent filling the start fields counts as focus (can be turned off).
- Rehber: her görev türü için ad soruluyor, hazır şaka adlar yok; dersler AKTS (ECTS) ya da ulusal krediyle; haftalık saatler boş başlıyor, öneriler soluk örnek; 13 temanın hepsi ve tam ekran önizleme; Dinamik görseller ve Parıltı açık başlıyor, kapatılabiliyor; cihaz adımı “Elle eşleme” / “Otomatik eşleme: senkron” ve seçilen yer rehber bitince açılıyor; ipucu sıklığı (kaç tane, günde/haftada/ayda); son adımda seçim ya da “Geç”; Geri her adımda doğru yere dönüyor. · Guide: asks a name for each task type, no joke defaults; courses with ECTS or Turkish national credits; weekly hours start empty with faded examples; all 13 themes with a full-screen preview; Dynamic visuals and Glow start on and can be turned off; the device step says “Manual” / “Automatic: sync” and the chosen part opens when the guide ends; tip frequency (how many, per day/week/month); the last step needs a choice or “Skip”; Back returns to the right place on every step.
- Ölçer'de Oturumlar kendi kutusunda kayıyor; kutunun yüksekliği seçilebiliyor. Üst sekmeler ve alt sekmeler kaydırınca da görünüyor (gizlenmeleri bir ayar). · In Progress the session list scrolls in its own box with a choice of height. Top tabs and sub-tabs stay visible while scrolling (hiding them is a setting).
- Ejderhalar: Dinamik görseller açıkken eserler ve yazılar hareket ediyor; bu temaya özel seçenek: “Ekranda kalıp aksın” ya da “Kayıp öbür yandan gelsin”. · Dragons: with Dynamic visuals the artworks and inscriptions move; an option just for this theme: “Drift and stay on screen” or “Slide away and come back”.
- Okuma kolaylığı %115/%130'da tema çizimleri pencereye sığıyor. Mola tablosundan “araştırmaya dayalı” etiketi kalktı (o çalışmada fark çıkmadı). · At 115%/130% reading size the theme art fits the window. The break table no longer says “research-based” (that study found no difference).
- Düzeltmeler: bitiş ekranı bir önceki bloğun notlarını kopyalıyordu; “Sonra bakarız”ı gizleyince boş liste çıkıyordu; uzun rehber sayfaları yukarı kaymıyordu; sayaç halkasının ekran okuyucu adı bazen boştu. · Fixes: the end screen copied the previous block's notes; hiding “Later” showed an empty list; long guide pages couldn't scroll up; the timer ring's screen-reader name was sometimes empty.

## 2026.12.17g
- Yeni rehber, her ekranda tek soru: önce dil (sonradan değiştirilebileceği yazıyor), sonra Flowy'nin amacı, öne çıkanları ve dayandığı çalışmalar; ne için kullanacağınız, dersleriniz (AKTS ve ders saatiyle), haftada neye kaç saat, mola, görünüm, cihazlar arası aktarma ve ayarlar hakkında bilgi isteyip istemediğiniz. · New guide, one question per screen: language first (with a note that it can be changed), then what Flowy is for, what stands out and the studies behind it; what you'll use it for, your courses (with ECTS and class hours), hours per week for each, breaks, look, moving records between devices, and whether you want to hear more about the settings.
- Rehberi geçenlere hazır görev listesi verilmiyor, yalnızca “Çalışma” adında tek bir görev. · Skipping the guide no longer adds a ready-made task list, only one task called “Focus”.
- Ayarları şimdi öğrenmek istemeyenlere sayaç dururken günde en fazla bir kısa ipucu; kapatılabilir. · If you don't want the settings explained now, you get at most one short tip a day while the timer isn't running; you can turn it off.
- Ayarlar → Kayıtlarım'da “Aktarma bağlantısı oluştur”: sunucu olmadan kayıtları başka bir cihaza taşır. · Settings → My data has “Make a transfer link”: moves your records to another device without a server.
- Blok sonu ekranı: önce odak puanı, notlar katlanmış, mola düğmesi en altta. · End-of-block screen: focus rating first, notes folded, break button at the bottom.
- “(isteğe bağlı)” etiketleri kalktı; rehberin başında bir kez her şeyin isteğe bağlı olduğu yazıyor. · The “(optional)” labels are gone; the guide says once at the start that everything is optional.
- Türkçe dışındaki dillerde Ölçer sayfasının başlığı o dildeki ad, yanında küçük “Ölçer”. Rehberde 5 tema, gerisi Ayarlar'da. · Outside Turkish the Progress page heading is the translated name with a small “Ölçer” beside it. The guide shows 5 themes, the rest are in Settings.
- Pomodoro düzeni Ekstra → Çalışma araçları'na taşındı. Mola seçeneklerinde makale künyesi yerine sade adlar. “1 blocks” düzeltildi. · The Pomodoro setup moved to Extra → Study tools. Break options have plain names instead of citations. Fixed “1 blocks”.

## 2026.12.17f
- Telefonda Başla düğmesi halkanın hemen altında; kısa ekranlarda halka küçülüyor, düğme kaydırmadan görünüyor. “İlk somut adımım” alanı düğmenin altına geçti. · On phones the Start button sits right under the ring; on short screens the ring shrinks so the button shows without scrolling. The “first concrete step” field moved below it.
- Rehber, Geç ya da Bitir denmeden kapanırsa Flowy açılınca yeniden geliyor. · The guide comes back when Flowy opens if it was closed without Skip or Done.
- Görünüm’ün simgesi suluboya paleti ve fırçası. “İnanılmaz detaylı ayarlar”ın adı “Yaratıcı mod: inanılmaz detaylı ayarlar”. Ölçer açıklamasında soyadı cümlesi yalnızca Türkçede. · The Look icon is a watercolour palette and brush. “Very detailed settings” is now “Creative mode: ridiculously detailed settings”. The surname sentence in the Ölçer note is Turkish-only.
- Düzeltmeler: blok sürerken öneri kartı görünmüyor; “Son 4 hafta” oranı Flowy’yi kullanmaya başlamadan önceki günleri saymıyor; “En sık bölünme nedeni” işaretlenmemiş bölünmeleri saymıyor; sekme değişince sayfa en üstten açılıyor; Molalar’daki seçenekler telefonda düzgün diziliyor; uzun bölüm başlıklarında simge kaymıyor. · Fixes: the suggestion card stays hidden while a block runs; the “last 4 weeks” share no longer counts days before you started using Flowy; “most common interruption” ignores unmarked ones; switching tabs opens the page at the top; break options line up properly on phones; icons no longer shift on long section headings.
- Bugün yapılan iki değişiklik sayfanın açılmasını engelliyordu (betik özeti güncellenmemişti); düzeltildi. · Two of today's earlier changes kept the page from opening (the script hash wasn't refreshed); fixed.

## 2026.12.17e
- Soranî çevirisi tamamlandı; Kurmancî ve Soranî’de arama kutusu metinleri de çevrili. Arapça, Farsça ve diğer dillerde eksik metinler İngilizce görünür. · The Sorani translation is complete; the search box texts are translated in Kurmanji and Sorani too. Missing texts in Arabic, Persian and other languages show in English.

## 2026.12.17d
- Ekstra’da yeni “Çalışma araçları” bölümü: ilk adım, “Bir engel çıkarsa…”, yorgunluk, odak puanı, mini WOOP ve son 4 haftanın oranı tek yerde, her biri ayrı açılıp kapanıyor. Kısayollar Ayarlar’a taşındı. · A new “Study tools” section in Extras: first step, “If something gets in the way…”, tiredness, focus rating, mini WOOP and the last 4 weeks’ share in one place, each with its own switch. Shortcuts moved to Settings.
- Arama kutusu yenilendi ve Ekstra’da da var: gündelik kelimeleri anlıyor (ör. “karanlık mod”, “yedek”, “senkron”), yazım hatalarını tahmin ediyor. Görünüm’den kapatılabiliyor. · The search box is redesigned and also in Extras: it understands everyday words (e.g. “dark mode”, “backup”, “sync”) and guesses typos. It can be turned off in Look.
- Kurmancî çevirisi tamamlandı. · The Kurmanji translation is complete.

## 2026.12.17c
- Güvenlik: Flowy yalnızca kendi betiğini çalıştırıyor. Yedekten, eşitleme sunucusundan, odadan ve çeviri dosyalarından gelen veri içeri alınmadan temizleniyor. · Security: Flowy runs only its own script. Data from backups, the sync server, rooms and translation files is cleaned before it comes in.
- “Başka bir cihazı bağla” bağlantısı ve e-posta bağlantısıyla giriş, bağlanmadan önce sunucuyu ya da hesabı gösterip soruyor. Çıkış yapınca oturum sunucuda da kapanıyor. · The “Connect another device” link and email-link sign-in show the server or account and ask before connecting. Signing out also ends the session on the server.
- Eski sürümler artık sitede açılmıyor; GitHub’dan indirilip bilgisayarda açılabiliyor. Başka bir sitenin içine gömülen Flowy çalışmıyor, kendi sekmesinde açmayı öneriyor. Çok eski, şifresiz oda bağlantıları kabul edilmiyor. · Old versions no longer open on the site; they can be downloaded from GitHub and opened on a computer. Flowy embedded inside another site doesn’t run and offers to open in its own tab. Very old, unencrypted room links are not accepted.
- Yeni şifreleme parolaları en az 12 karakter (İnanılmaz detaylı ayarlar’dan değiştirilebilir). · New encryption passphrases need at least 12 characters (adjustable in Very detailed settings).
- Telefon ipucu kaldırıldı. “Bir engel çıkarsa…” alanı varsayılan olarak kapalı, Ayarlar → Molalar → Başlarken’den açılıyor. Türkçede Ölçer başlığındaki açıklama gizli. · The phone tip was removed. The “If something gets in the way…” field is off by default and can be turned on in Settings → Breaks → When starting. The Ölçer heading note is hidden in Turkish.
- Metinler Şiddetsiz İletişim’e göre gözden geçirildi: yargı yerine gözlem, gerekçesiyle rica. · Texts were reviewed with Nonviolent Communication in mind: observations instead of judgments, requests with their reasons.
- Sayaç çalışırken daha az iş yapıyor (pil için). · The timer does less work while running (easier on the battery).

## 2026.12.17b
- Molalar ayarında “Pomodoro düzenini kur” düğmesi: 25 dakikada nazik bir uyarı, 5 dakika mola. “Flowy düzenine dön” eski ayarlara döndürür. Sayaç yine kendi kendine durmaz. · A “Set up Pomodoro” button in break settings: a gentle nudge at 25 minutes and 5-minute breaks. “Back to Flowy’s defaults” undoes it. The timer still never stops by itself.
- Orana göre molada 15 dakikalık ve daha uzun bloklardan sonra mola en az 5 dakika. İki sayı da İnanılmaz detaylı ayarlar’da. · With the ratio rule, blocks of 15 minutes or more get at least a 5-minute break. Both numbers are in Very detailed settings.
- Blok sonunda isteğe bağlı “Ne kadar yorgunsunuz?” (1–5). 4 ya da 5 seçerseniz önerilen mola uzar. Ayarlar → Molalar’dan kapatılabilir. · An optional “How tired are you?” (1–5) at the end of a block. Picking 4 or 5 lengthens the suggested break. It can be turned off in Settings → Breaks.
- Başlamadan önce telefonu başka odaya bırakma ya da Rahatsız Etme’yi açma ipucu, iPhone, Android, Mac ve Windows için adım adım. “Bugün gösterme” ile o gün kapanır, Ayarlar’dan tamamen kapatılabilir. · Before starting, a tip to leave your phone in another room or turn on Do Not Disturb, with steps for iPhone, Android, Mac and Windows. “Hide for today” hides it for the day; it can be turned off in Settings.
- Plan → Bugün’de isteğe bağlı mini WOOP (dilek, en iyi sonuç, engel, plan). Plan satırı o gün sayacın altında görünür. · Optional mini WOOP in Plan → Today (wish, outcome, obstacle, plan). The plan line shows under the timer that day.
- Beraber çalış odasında isteğe bağlı “Bugünkü hedefim”. Ölçer → Rapor’da “Bu haftanın özetini paylaş” düğmesi (telefonda paylaşma penceresi, bilgisayarda kopyalama). · An optional “My goal for today” in study rooms. A “Share this week’s summary” button in Progress → Report (share sheet on phones, copy on computers).
- “İlk somut adımım”ın altında isteğe bağlı “Bir engel çıkarsa…” satırı. Yazdığınız plan sayaç çalışırken görünür. · An optional “If something gets in the way…” line under “My first concrete step”. Your plan shows while the timer runs.
- Gün içinde uzun bir ara vermeden yaklaşık 2,5 saat odaklandıysanız, blok sonunda 25 dakikalık bir mola önerilir. Eşikler İnanılmaz detaylı ayarlar’dan değiştirilebilir. · After about 2.5 hours of focus without a long rest, the end of a block suggests a 25-minute break. The thresholds can be changed in Very detailed settings.
- Blok sonunda isteğe bağlı “Ne öğrendim, neyi anlamadım?” ve “Sonuç” alanları. Kayıtta, raporda ve CSV’de görünür. · Optional “What did I learn, what’s unclear?” and “Result” fields at the end of a block. They show in the log, the report and the CSV.
- Plan → Bugün: en az 3 günü planlanmış görevlerde son 4 haftada yapılanın planlanana oranı görünür. · Plan → Today: for tasks planned on at least 3 days, the share of planned time you actually did over the last 4 weeks.
- CSV’lerde engel planı, öğrendiklerim, sonuç ve yorgunluk sütunları var; yedekten yüklerken de okunuyor. · The CSVs have if-then plan, learned, result and tiredness columns, and importing reads them back.
- Yeni metinler şimdilik Türkçe ve İngilizce. · New texts are in Turkish and English for now.

## 2026.12.17a
- Varsayılan tema artık Su. Flowy’nin simgesi de su temasının renklerinde (mavi halka, turkuaz dalga). Kendi temasını seçmiş olanlarda bir şey değişmez. · Water is now the default theme, and Flowy’s icon uses its colours (blue ring, turquoise wave). Nothing changes for people who already picked a theme.
- İhtiyaç ve duygu notu yeni kullanıcılarda ve bu ayara hiç dokunmamış olanlarda açık geliyor. Ekstra → Bloklar ve düzen’den kapatılabilir. · The needs and feelings note is on for new people and for anyone who never touched that setting. It can be turned off in Extras → Blocks and layout.
- Plan → Hafta → Haftalık toplam telefonda düzeldi: görev adları artık kaybolmuyor. Her satırda üstte ad ve süre, ortada çubuk, derslerde altta “Beklenen: yaklaşık …” ve “Planı tamamla”. Beklenen süreler çeyrek saate yuvarlanıyor, “4 sa 0 dk” yerine “4 sa” yazıyor. · Plan → Week → Weekly total fixed on phones: task names no longer disappear. Each row has the name and time on top, the bar in the middle, and for courses “Expected: about …” and “Fill the plan” below. Expected times are rounded to quarter hours, and “4 h 0 min” now reads “4 h”.
- Haftalık tablodaki “Her güne” düğmesi görev adının altına taşındı, telefonda kesilmiyor. · The “Every day” button in the week table moved under the task name, so it isn’t cut off on phones.
- Ayarlar → Kayıtlarım: başka bir cihazda zaten eşitliyorsanız ne yapacağınız adım adım yazıyor (yeni sunucu kurmadan, “Başka bir cihazı bağla” bağlantısıyla ya da sunucu adresi ve anahtarla; sonra aynı e-posta ve parolayla giriş). · Settings → My data: step-by-step instructions for when you already sync on another device (no new server; use the “Connect another device” link or the server URL and key, then sign in with the same email and password).
- Ölçer sayfasının başlığı her dilde “Ölçer”, altında çevirisi. Yanındaki i düğmesi anlamını anlatıyor. · The Progress page is titled “Ölçer” in every language, with the translation beside it. The i button explains the name.
- Düzen’deki gizli kapı açıldıktan sonra yeniden kapatılabiliyor. · The hidden door in Layout can be closed again.
- Koyu modda görev kartlarındaki “bugünün hedefi” vurgusu daha belirgin. Ölçer’deki ders satırları telefonda taşmıyor. · The “today’s goal” highlight on task cards is clearer in dark mode. Course rows in Progress no longer overflow on phones.
- Şifreli kayıtlar artık sunucudaki yerlerine bağlı (AES-GCM AAD): biri sunucuda iki kaydın yerini değiştirirse Flowy bunu kabul etmez. Eski kayıtlar okunmaya devam ediyor. · Encrypted records are now bound to their place on the server (AES-GCM AAD): if someone swaps two records on the server, Flowy won’t accept them. Old records can still be read.
- Güncelleme çubuğu, kayıtların ve ayarların olduğu gibi kaldığını söylüyor. Görev kartı metinleri 23 dile çevrildi. Paylaşım görseli ve README ekran görüntüleri yenilendi. · The update bar says your data and settings stay as they are. Task card texts are translated into 23 languages. The share image and README screenshots were renewed.

## 2026.12.16zj
- 1 dakikadan kısa bloklar da kaydediliyor (en kısa blok artık 1 saniye, İnanılmaz detaylı ayarlar’dan değiştirilebilir). 1 dakikanın altındaki süreler saniyeyle yazılıyor. Elle eklemede dakikanın yanında saniye de var, 24 saate kadar. · Blocks under a minute are saved (the shortest block is now 1 second, adjustable in Very detailed settings). Durations under a minute are shown in seconds. Manual entry takes minutes and seconds, up to 24 hours.
- Plan: “Bugün”de yapılan değişikliğin yalnızca bugün için olduğu, “Hafta”da yapılanın her hafta tekrar ettiği yazıyor. · Plan: “Today” says changes are for today only, “Week” says changes repeat every week.
- Krediyle bir günün hedefinin en fazla ne kadar azalacağı (%50) artık Molalar’daki notun içinden değiştirilebiliyor. · How much credit can lower a day’s target (50%) can now be changed right in the note under Breaks.
- Sabit kurallar ayarlanabilir oldu (İnanılmaz detaylı ayarlar → Sayılar): en uzun mola, boştaki ipucunun kaç blok görüneceği, Ölçer’de ilk kaç oturum görüneceği, haftalık plan uyarıları, yedek hatırlatması, otomatik yedeklerin kaç gün saklanacağı. Haftalık plandaki mola tahmini sizin mola oranınızı kullanıyor. · Fixed rules are now adjustable (Very detailed settings → Numbers): longest break, how many blocks the idle tip shows for, how many sessions Progress shows first, week plan warnings, backup reminder, days to keep automatic backups. The week plan's break estimate uses your break ratio.
- Gereksiz sınırlar genişledi: mola oranı 1–30, uzun blok hatırlatması 5–720 dk, plan ve ders alanları 24 saate kadar, görev adları 200 karakter. · Needless limits widened: break ratio 1–30, long block reminder 5–720 min, plan and course fields up to 24 hours, task names up to 200 characters.
- Çalışma odaları: yeni odalarda mesajlar uçtan uca şifreli. Anahtar bağlantının içinde durur ve sunucuya hiç gitmez. Odaya yeni katılan kişi, odadakileri hemen görüyor. · Study rooms: in new rooms, messages are end-to-end encrypted. The key is inside the link and never goes to the server. Someone who just joined sees the others right away.
- Gizlilik: şifreli kayıtların yanında sunucuda açık zaman bilgisi kalmıyor. Parolalar her cihazda aynı Unicode biçimine çevriliyor (Türkçe harfler farklı klavyelerde sorun çıkarmasın diye). Dış sitelere hangi sayfadan gelindiği gönderilmiyor. · Privacy: encrypted records no longer carry cleartext times on the server. Passphrases are put into the same Unicode form on every device (so Turkish letters typed on different keyboards match). No referrer is sent to other sites.
- Ayarlardaki onay kutuları ve seçim düğmeleri biraz büyüdü (24 px). · Checkboxes and radio buttons in Settings are a little larger (24 px).

## 2026.12.16zi
- Sayaçta açılır liste yerine görev kartları. 📌 ile sabitlenenler en üstte, sonra bugün hedefi olanlar: hedefe ulaşmadıysa vurgulu ("12/30 dk"), ulaştıysa ✓. “Düzenle” ile sürükleyerek ya da ↑ ↓ ile sıralanır, 👁 ile sayaçta gizlenir (kayıtlar yerinde kalır). · Task cards replace the dropdown in the timer. Pinned (📌) tasks come first, then today's goals: highlighted until reached ("12/30 min"), ✓ after. “Edit” lets you reorder by dragging or with ↑ ↓, and 👁 hides a task in the timer (its records stay).
- Plan → Hafta: her görevin yanında “Her güne”. Seçili günün dakikalarını bütün çalışma günlerine kopyalar, “Geri al” ile geri alınır. · Plan → Week: an “Every day” button on each task copies the chosen day's minutes to every working day, with undo.
- İnanılmaz detaylı ayarlar: “Süreleri saniyesiyle göster”. Saniyeler zaten hep sayılıyordu, artık istenirse yazılıyor. · Very detailed settings: “Show durations with seconds”. Seconds were always counted; now they can be shown.
- Çalışma odaları: başka birinin sunucusundaki odaya linkle katılmadan önce soruluyor. Odadakilerden gelen bilgiler süzülüyor (önceden biri odaya kod sokabilirdi). Odadayken “Beraber çalış” bloğu gizli olsa da görünüyor. · Study rooms: you're asked before joining a room on someone else's server from a link. What others in the room send is checked (before, someone could inject code). The room block shows while you're in a room even if it was hidden.
- Şifreleme: anahtar bu cihazda okunamaz biçimde saklanıyor (IndexedDB, dışa aktarılamaz), eski kopya kendiliğinden taşınıyor. Parolayı değiştirmek ya da yeni kurtarma kodu almak için bir kez şu anki parola soruluyor. Oturumu kapatınca anahtar cihazdan siliniyor. Yeni kilitler PBKDF2 600.000 tur kullanıyor, eski kilitler parolayla ilk açılışta yükseltiliyor. · Encryption: the key is stored on this device in a form scripts can't read out (IndexedDB, non-extractable); the old copy moves over by itself. Changing the passphrase or making a new recovery code asks for the current passphrase once. Signing out removes the key from the device. New locks use PBKDF2 with 600,000 rounds; old locks are upgraded the first time you unlock with the passphrase.
- Sayfaya Content-Security-Policy eklendi: ağ bağlantıları yalnızca Supabase'e gidebilir. Kurulum ve eşitleme, Supabase'te yeni kayıtlar açıksa uyarıyor ve nasıl kapatılacağını anlatıyor. Yeni kimlikler zaman bilgisi taşımıyor. · A Content-Security-Policy was added: network requests can only go to Supabase. Setup and sync warn if new sign-ups are open on your Supabase project and explain how to turn them off. New ids carry no time.

## 2026.12.16zh
- Eşitleme hesabı için “Parolamı unuttum”: e-postaya sıfırlama bağlantısı gider, bağlantıya dokununca Flowy açılır ve yeni parola sorar. · “I forgot my password” for the sync account: a reset link goes to the email; tapping it opens Flowy, which asks for a new password.
- Yedek hatırlatması: eşitleme kapalıysa, en az 5 oturum varsa ve 30 gündür yedek indirilmediyse Sayaç ekranının üstünde tek dokunuşla yedek indiren bir kutu çıkar. “Bir hafta sonra hatırlat” ile ertelenir. · Backup reminder: with sync off, at least 5 sessions and no backup saved for 30 days, a box at the top of the Timer offers a one-tap backup download. “Remind me in a week” snoozes it.
- Rehbere “Kayıtlarım güvende mi?” konusu: yedeklerin nerede durduğu, neye karşı korumadığı, kurtarma kodu. 23 dilde. · A “Is my data safe?” guide topic: where backups are, what they don't protect against, the recovery code. In all 23 languages.

## 2026.12.16zg
- Gökkuşağı temasından bulutlar kaldırıldı. · Clouds removed from the Rainbow theme.

## 2026.12.16zf
- Gökkuşağı: düz bulutların yerine pembe-şeftali, lila-gök mavisi ve nane yeşili geçişli, kabarık, parlak kenarlı bulutlar. Gökkuşağının iki ucundaki bulutların uyuyan yüzleri var. · Rainbow: the plain clouds are replaced by fluffy clouds in pink-peach, lilac-sky and mint gradients with bright highlights. The two clouds at the rainbow's ends have sleeping faces.

## 2026.12.16ze
- Ayarlar'daki “Cihazlar” bölümünün adı “Uygulama olarak kur” oldu (23 dilde). · The “Devices” section in Settings is renamed “Install as an app” (in all 23 languages).

## 2026.12.16zd
- Kurulum adımları (iPhone, Android, Mac, Windows) bilgisayarla arası iyi olmayanlar için yeniden yazıldı: her düğmenin nerede olduğu ve neye benzediği yazıyor (örneğin adres çubuğunun sağındaki, içinde aşağı ok olan küçük dizüstü bilgisayar simgesi). Mac'te Brave de anlatılıyor. · Install steps (iPhone, Android, Mac, Windows) are rewritten for people who aren't comfortable with computers: each button is described by where it is and what it looks like (for example the small laptop icon with a down arrow at the right of the address bar). Brave on Mac is covered.

## 2026.12.16zc
- Hava: kuşlar artık kanat çırpıp süzülen, gövdesi ve kuyruğu olan kuşlar; ekranı yavaşça tek yönde geçiyorlar. Sağ altta yavaşça dolaşan, halkaları kıvrılan bir hortum. · Air: birds now have a body and tail, flap and glide, and cross the screen slowly in one direction. A slowly wandering tornado with twisting rings at the bottom right.
- “Hareketli tema”nın adı “Dinamik görseller” oldu. Yanına hareket hızı ayarı geldi: çok yavaş, yavaş, normal, hızlı. · “Moving theme” is now “Dynamic visuals”, with a motion speed setting next to it: very slow, slow, normal, fast.
- Düzeltme: hareket açıkken bazı bulutlar, yapraklar ve dönen şekiller ekranın köşesine kayıyordu (CSS hareketi SVG konumunu siliyordu). · Fix: with motion on, some clouds, leaves and spinning shapes jumped to the corner of the screen (the CSS motion replaced their SVG position).

## 2026.12.16zb
- Rehberin başında konu seçimi: Molalar, Plan, Ölçer, aklınıza gelenler, eşitleme, görünüm, erişilebilirlik, kısayollar, ücret ve gizlilik. Her seçeneğin altında ne ekleyeceği yazar; işaretlenenler rehbere eklenir, kaldırılanlar çıkar. Seçim hatırlanır. 23 dile çevrili. · The guide starts with topics to pick: breaks, Plan, Progress, stray thoughts, sync, look, accessibility, shortcuts, cost and privacy. Each says what it adds; ticked ones are added to the guide, unticked ones removed. The choice is remembered. Translated into all 23 languages.
- Ayarlar'da Molalar ve Görünüm açık başlar, diğer bölümler kapalı. · In Settings, Breaks and Look start open; the other sections start closed.
- Büyü teması: sağ alttaki yeşil alevler artık altında ateş yanan, köpüren bir kazan. Eski çizimin ikinci bir kopyası yeni çizimi eziyordu, düzeltildi. · Magic theme: the green flames at the bottom right are now a bubbling cauldron over a fire. A second copy of the old drawing was overriding the new one; fixed.
- Hilaller (Gece, Güneş-ay, Büyü) Parıltı açıkken dolunay gibi yuvarlak değil, kendi biçimleri boyunca parlar. · With Glow, crescents (Night, Sun-moon, Magic) glow along their own shape instead of as a round full-moon halo.
- Mac kurulum adımlarına Brave eklendi. · Brave is added to the Mac install steps.

## 2026.12.16za
- Ayarlar ve Ekstra'daki bölümler kapalı başlar. Başlığa ya da üstteki simgeye dokununca açılır, açık kalanı Flowy hatırlar. Aç/kapat düğmesi büyüdü (48 px). · Sections in Settings and Extras start closed. Tap the heading or the icon at the top to open one; Flowy remembers what you left open. The open/close button is bigger (48 px).

## 2026.12.16z

**Temalar · Themes**
- Telefonda temalar tüm ekranı kaplıyor: üst kısım başlığın altında, alt kısım en altta, arası temaya uygun küçük süslerle dolu. · On phones the themes fill the whole screen: the top part under the header, the bottom part at the bottom, and theme-fitting details in between.
- Her temaya yeni süsler ve kendi hareketleri: Ateş'te boy boy alevler (heybetli olanlar ve yüzlü minik alevler), yükselen kıvılcımlar, duman; Gece'de kayan yıldızlar, çamlar; Orman'da düşen yapraklar, ateş böcekleri, mantar; Rüzgâr'da sürüklenen bulutlar, akan rüzgâr, uçurtma, karahindiba tohumları; Gökkuşağı'nda ışıldayan şeritler; Sevgi'de atan kalpler, yürüyen patiler, çiçekler; Güneş-ay'da dönen ışınlar, terazi; Bilim'de flaskta kabarcıklar, benzen halkası; Büyü'de dönen rün çemberi, titreşen yeşil alevler; Su'ya balıklar; Toprak'ta büyüyen filizler, kelebekler, salyangoz; Hava'da kuşlar, süzülen tüyler. · New details and their own motion for every theme: flames of many sizes in Fire (grand ones and tiny ones with faces), rising sparks and smoke; shooting stars and pines at Night; falling leaves, fireflies and a mushroom in Forest; drifting clouds, flowing wind, a kite and dandelion seeds in Wind; shimmering bands in Rainbow; beating hearts, walking paw prints and flowers in Love; turning rays and scales in Sun, moon, truth; bubbles in the flask and a benzene ring in Science; a turning rune circle and flickering green flames in Magic; fish in Water; growing sprouts, butterflies and a snail in Earth; birds and floating feathers in Air.
- Parıltı açıkken her temada kendi ışıltıları: ay ve güneş haleleri, ateş böcekleri, kıvılcım ışığı, yıldız parıltıları. · With Glow, each theme has its own glints: moon and sun halos, fireflies, fire light, star sparkles.
- Tema adları ve açıklamaları 23 dile çevrildi. · Theme names and descriptions are translated into all 23 languages.
- Süslerin üstündeki yazılar (ipucu satırı, halka açıklaması, başlıklar) arka plan renginde hafif bir halayla okunaklı. · Text on top of the art (tip line, ring caption, headings) keeps a soft halo so it stays readable.

**Plan**
- Görevler Ayarlar'dan Plan'a taşındı: görev ekleme, ad, renk, gizleme ve silme orada. Enter ile de eklenir. · Tasks moved from Settings to Plan: adding, renaming, colors, hiding and deleting are there. Enter adds a task too.

**Geliştirme · Development**
- Testler GitHub Actions'ta her push ve çekme isteğinde çalışıyor. · Tests run on GitHub Actions on every push and pull request.

## 2026.12.16y
- Telefonda üstteki süs başlığın tam altında sabit durur, başlık kaydırırken gizlenince zıplamaz. Bölme çizgisi temaya göre seçilir; gökkuşağı yayları ve ejderha panoları ikiye bölünmez. · On phones the top art stays fixed just under the full header and no longer jumps when the header hides while scrolling. The split line depends on the theme, so rainbow arcs and dragon panels are not cut in two.

## 2026.12.16x
- Telefonda tema süsleri ikiye bölünür: üst kısmı başlığın altında, alt kısmı ekranın altında. Önceden hepsi aşağıda toplanıyordu. · On phones the theme art is split: its top part sits under the header, its bottom part at the bottom of the screen. Before, all of it was crowded at the bottom.
- Su temasına şelale: Hareketli temada su akar, dibinde köpük kabarır; Parıltı açıkken şelale ışıldar. · Water theme gets a waterfall: with Moving theme the water falls and foam swells at its foot; with Glow it shines.

## 2026.12.16w
- Su teması: dört kat dalga, boy boy kabarcıklar. Hareketli temada dalgalar farklı hızlarda akar, kabarcıklar yükselir. Parıltı açıkken su yüzeyinde ışıltılar yanıp söner. · Water theme: four layers of waves and bubbles of many sizes. With Moving theme, waves flow at different speeds and bubbles rise. With Glow on, glints sparkle on the water.

## 2026.12.16v
- Ayarlar'da arama kutusu. Ayarlar ve Ekstra'daki başlıkları, ayarları ve ipuçlarını bulur; Türkçe harfler fark etmez. Enter ilk sonuca gider. · A search box in Settings. It finds headings, settings and tips in Settings and Extras, ignoring accents. Enter opens the first result.
- Rehbere iki satır: cihazlar arası eşitleme, ve Flowy'nin ücretsiz, reklamsız, açık kaynak olduğu, veri toplamadığı. · Two new guide lines: syncing across devices, and that Flowy is free, ad-free, open source and collects no data.
- Kendi temam → Motif listesinde ilk dört seçenek artık tema adlarıyla (Rüzgâr ve bulutlar, Gökkuşağı, Gece, Orman), diğerleri gibi. "Ekstra → Bloklar" geçen metinler bölümün gerçek adına (Bloklar ve düzen) çevrildi. · In My own theme → Motif, the first four options now use theme names like the rest. Texts that said "Extras → Blocks" now use the section's real name (Blocks and layout).
- Çeviri araçları: `tools/l10n.mjs`, Weblate için `lang/en.json`, `TRANSLATING.md`. Boş çeviriler İngilizceye düşer. · Translation tools: `tools/l10n.mjs`, `lang/en.json` for Weblate, `TRANSLATING.md`. Empty translations fall back to English.

## 2026.12.16u
- Rehberde karışık emojiler yerine uygulamanın kendi simgeleri, hizalı satırlar. · The guide uses the app's own icons instead of mixed emoji, in aligned rows.
- Halka açıklaması ve kurtarma kodu metinleri 23 dilde çevrili. · Ring caption and recovery code texts translated into all 23 languages.

## 2026.12.16t

**Yeni · New**
- Ejderhalar teması: Çin, Japonya, Avrupa, Mezoamerika ve Bizans'tan kamu malı eski eserlerden ejderhalar, mürekkep baskısı gibi; Lao Tzu, Delfi ve rün yazıtları. · Dragons theme: dragons from public-domain artworks from China, Japan, Europe, Mesoamerica and Byzantium, as ink prints; inscriptions from Lao Tzu, Delphi and runes.
- Her temanın altında kısa bir açıklama. · A short description under every theme.

**Daha sade · Simpler**
- Sayaç ekranı: ipucu yazısı yalnızca ilk birkaç blokta, halkanın açıklaması yalnızca halkada yazmayan bir şey gösterdiğinde, boş "Sonra bakarız" listesi gizli. · Timer screen: the tip shows only for the first few blocks, the ring caption only when the ring shows something not already written, the empty Later list is hidden.
- Ölçer: son 10 oturum ve "Daha eski oturumları göster"; Oturumlar başta kapalı. · Progress: the last 10 sessions and "Show older sessions"; Sessions starts folded.

**Düzeltmeler · Fixes**
- Ay takviminde gelecek günler dolu görünüyordu. · Future days looked filled in the month calendar.
- Hedefi aşınca çıkan yazı (yüksek kontrastta da) okunur. · The over-target text is readable (also in high contrast).
- Tema çiziminin üstündeki yazıların arkasında hafif bir hale var. · A soft halo behind text over theme art.
- Çeviriler: "Sonra" düğmelerinde kalan tırnaklar, İbranice, Amharca ve Portekizce düzeltmeler. · Translations: leftover quotes on "Later" buttons, Hebrew, Amharic and Portuguese fixes.

## 2026.12.16s

**Düzeltmeler · Fixes**
- Flowy iki sekmede açıkken bir sekmedeki değişiklik öbüründekini silebiliyordu. Artık sekmeler birbirinin değişikliğini alıp birleştiriyor. · With Flowy open in two tabs, a change in one could wipe out the other. Tabs now merge each other's changes.
- Uzun görev adları telefonda görev seçicisini taşırmıyor. Görev adları en fazla 80 karakter. · Long task names no longer overflow the task picker on phones. Task names are limited to 80 characters.
- %150 yazı boyutunda telefonda sayaç halkası ekrandan taşmıyor, üst menü tek satırda kalıyor. · At 150% text size the timer ring fits on phones and the top menu stays on one row.

**Daha dürüst bilgi · More honest information**
- "Neden böyle?" kartları düzeltildi: Smits ve ark. (2025) kademeleri doğru yazıldı (15 dk kademesi Flowy'nin eklemesi olarak işaretli), Göksu ve ark. (2026)'nın yöntemi düzeltildi, Biwer ve ark. (2023) karşıt kanıt olarak eklendi, etki büyüklükleri ve DOI bağlantıları geldi. "Önerilen" yerine "varsayılan" yazıyor. · "Why it works this way" cards corrected: the Smits et al. (2025) steps are right (the 15-minute step is marked as Flowy's addition), the Göksu et al. (2026) design is fixed, Biwer et al. (2023) added as counter-evidence, effect sizes and DOI links added. "Recommended" now reads "default".
- Kurulumdaki saat dağılımı metni gerçekte ne olduğunu söylüyor. · The setup text now says how hours are really split.
- Bildirimler bölümünde: telefonda Flowy ekranda değilken mola sonu uyarısı gecikebilir. · Notifications section: on phones the end-of-break alert can be late when Flowy isn't on screen.
- Eski, yazarın sunucusuna otomatik bağlanma yolu kaldırıldı. Kodda başka birinin sunucusuna giden otomatik bir yol yok. · The old automatic link to the author's server is gone. No automatic path to anyone else's server is left in the code.

**Yeni · New**
- Bitir'den sonra önerilen mola ve "Molaya başla" en üstte. · After Finish, the suggested break and "Start break" come first.
- Halkanın altında ne gösterdiği yazıyor (hedefe göre, saat başı ya da molanın kalanı). Ekran okuyucular da duyar. · Under the ring it says what it shows (toward the target, the hour, or the break left). Screen readers hear it too.
- Ayarlar → Molalar → "Odak puanını sor" ile blok sonundaki 1–5 puanı kapatabilirsiniz. · Settings → Breaks → "Ask for a focus rating" turns off the 1–5 rating after a block.
- Plan: daha açık haftalık toplamlar, beklenen süre çizgisi ve "Planı tamamla", açıklamalı ders kartları, var olan bir görevi ders yapma. · Plan: clearer weekly totals, an expected-time line and "Fill the plan", course cards with a plain explanation, turning an existing task into a course.
- Ölçer: Dersler bloğu, son 12 hafta ve ay takvimi (kıyas cümlesi yok), telefonda daha geniş grafik sütunları. · Progress: a Courses block, the last 12 weeks and a month calendar (no comparisons), wider chart columns on phones.
- Aynı şeyin tek adı var: "Sonra bakarız", "Beraber çalış". · One name per thing: "Later list", "Study together".
- Dil değişince adını hiç değiştirmediğiniz varsayılan görevler de o dile geçer. Yüzdeler dile göre yazılır (%25 · 25%). · Default tasks you never renamed follow the language. Percentages follow the language (%25 · 25%).
- Yedek dosyalarının adı `flowy-yedek-…` ve `flowy-kayitlar-…`. Eski adlı yedekler de içe alınır. · Backup files are named `flowy-yedek-…` and `flowy-kayitlar-…`. Old backups still import.
- Bağlantı paylaşılınca önizleme görseli çıkar, sekmede simge görünür. · Shared links show a preview image, and the tab shows an icon.

## 2026.12.16n – 2026.12.16r
- Tek parça tema çizimi (bilgisayarda tam ekran, telefonda altta), telefonda kaydırırken sabit kalıyor. · One-piece theme art (full screen on computers, at the bottom on phones), steady while scrolling.
- Ölçer'de simgeli, açılır kapanır başlıklar. Bölümlerin açık/kapalı hali hatırlanıyor. · Progress has icon headings that fold. Open/closed sections are remembered.
- Kurulumda ana ekran blokları ve okuma kolaylığı adımı. · Setup asks which blocks go on the main screen and about easier reading.
- Son 14 gün sütunları, dokununca o günün süresi ve planı. · Last 14 days as columns; tap for that day's time and plan.
- Bloklar ve Düzen birleşti. Ayarlar ve Ekstra kullanım sırasına göre dizildi. · Blocks and Layout merged. Settings and Extras ordered by use.

## 2026.12.16 – 2026.12.16m
- Değiştirilebilir kısayollar, şifreleme için kurtarma kodu ve parola değiştirme, bir bağlantıyla başka cihaz bağlama. · Changeable shortcuts, recovery code and passphrase change for encryption, connecting another device with a link.
- İsteğe bağlı hareketli ve parıltılı temalar ("Görsel kokoşluk"), daha zengin Bilim ve Büyü temaları. · Optional moving and glowing themes ("Eye candy"), richer Science and Magic themes.
- "Neden böyle?" kanıt kartları. · "Why it works this way" evidence cards.

## 15 Aralık 2026 · December 15, 2026
- İlk açık kaynak sürümler: ileri sayan sayaç, Flowtime tarzı molalar, görevler, plan, Ölçer, raporlar. · First open source versions: count-up timer, Flowtime-style breaks, tasks, plan, Progress, reports.
- Ortak sunucu yok: isteyen kendi Supabase sunucusunu kurar, uçtan uca şifreleme isteğe bağlı. · No shared server: anyone who wants sync sets up their own Supabase server; end-to-end encryption is optional.
- Beraber çalışma odaları, günlük yedekler, sormadan güncellenmeme, 23 dil, erişilebilirlik ayarları, temalar. · Study-together rooms, daily backups, ask-first updates, 23 languages, accessibility settings, themes.
