# Flowy

**İleri sayan, ücretsiz ve açık kaynak bir odak sayacı.** Molayı ne kadar çalıştığınıza göre önerir. Reklam yok, takip yok, hesap gerekmez. Kayıtlarınız cihazınızda kalır.
**A free, open source focus timer that counts up.** It suggests a break based on how long you worked. No ads, no tracking, no account. Your data stays on your device.

👉 **https://alihanolcer.github.io/flowy/** · tarayıcıda açın, isterseniz uygulama olarak kurun · open it in a browser, install it as an app if you like

<p>
<img src="docs/screenshot-desktop.png" alt="Flowy'nin sayaç ekranı: 37 dakikadır süren bir blok ve bugünün görev listesi · Flowy's timer screen: a block running for 37 minutes and today's task list" width="640">
<img src="docs/screenshot-phone.png" alt="Telefonda koyu temada Ölçer: bu haftanın özeti · Progress on a phone in dark mode: this week's summary" width="200">
</p>

[Türkçe](#türkçe) · [English](#english) · [Değişiklikler · Changelog](CHANGELOG.md)

---

## Türkçe

Flowy ileri sayan bir çalışma sayacı. Durdurduğunuzda, ne kadar çalıştığınıza göre bir mola önerir. Başarıyı bitirdiğiniz sayfayla değil, gerçekten odaklandığınız dakikalarla ölçer.

### Neler yapabilirsiniz

- Sayacı başlatın, akışınız bozulmadıkça devam edin. 25. dakikada zorla durmaz.
- Ana ekran sade: sayaç, bugünün listesi, ilk adım, sonra bakarız listesi ve −5 / +5 düzeltme. Beraber çalışma, ihtiyaç-duygu notları ve diğerleri Ekstra → Bloklar'dan eklenir, istemediğinizi de oradan kaldırırsınız. Flowy arada bir birini önerir, istemezseniz bir daha sormaz.
- Her görev için günlük ve haftalık dakika hedefi koyabilir ya da hedefleri tamamen gizleyebilirsiniz.
- Haftanızı gün gün planlayabilir, ders saatlerini ve ECTS'den tahmini çalışma süresini ekleyebilirsiniz.
- Her bloğun sonunda ne yaptığınızı bir cümleyle yazabilir, istediğiniz tarih aralığı için metin, Markdown ya da CSV rapor alabilirsiniz.
- Arkadaşlarınızla aynı odada çalışabilirsiniz. Odakta mı, molada mı, hangi görevde, kaç dakikadır: neyi paylaşacağını herkes kendisi seçer. Oda hiçbir şeyi kaydetmez.
- İsterseniz araştırmalara dayanan küçük araçları açabilirsiniz: bir engel çıkarsa ne yapacağınız, Plan'da mini WOOP, blok sonunda ne öğrendiğiniz ve ne kadar yorgun olduğunuz, uzun çalışınca uzun mola önerisi, Pomodoro düzeni. Hangi kanıta dayandıkları [docs/arastirma-odak-mola-planlama.md](docs/arastirma-odak-mola-planlama.md) dosyasında.
- 13 tema arasından seçebilirsiniz: rüzgâr, gökkuşağı, gece, orman, sevgi, bilim, büyü, ejderhalar, güneş-ay-gerçek ve dört element. Her temanın altında kısa bir açıklaması var.

### Erişilebilirlik

Yazı boyutu, okuması kolay bir yazı tipi (Atkinson Hyperlegible), geniş satır aralığı, yüksek kontrast, hareketleri azaltma ve hedefleri gizleme Ayarlar → Erişilebilirlik bölümünde. Ekran okuyucu kullanıyorsanız sayacın başladığını, durduğunu ve molayı sesli duyarsınız. Neyi test ettiğimiz ve neyi henüz edemediğimiz [ACCESSIBILITY.md](ACCESSIBILITY.md) dosyasında.

### Diller

Türkçe, İngilizce, Kurmancî ve Soranî tam. Arapça, Farsça, Azerbaycanca, Ermenice, İbranice, Svahili, Hausa, Amharca, Yoruba, Somalice, Zuluca, İspanyolca, Fransızca, Almanca, Portekizce, Rusça, Çince, Japonca, Korece, Hintçe ve Endonezce'de ana ekran, kurulum ve ayar başlıkları çevrili. Eksik kalan yerler İngilizce görünür. Bu çeviriler Claude ile yapılmış taslaklar, düzeltmeye çok açığız. Zazaca, Lazca, Çerkesçe, Igbo, Oromo ya da başka bir dili ekleyebilecek biri varsa çok sevinirim. Dosyalar `lang/` klasöründe, nasıl yapılacağı [CONTRIBUTING.md](CONTRIBUTING.md) dosyasında.

### Nasıl açılır

1. Tarayıcıda yukarıdaki adresi açın.
2. Telefona ya da bilgisayara uygulama olarak kurabilirsiniz. Adımlar uygulamada Ayarlar → Cihazlar bölümünde, cihazınıza göre yazıyor.
3. Tamamen çevrimdışı kullanmak için Ayarlar → Hakkında → Çevrimdışı sürümü indir'e basın. Dosyaya çift tıklamanız yeterli.

### Kayıtlarınız

Kayıtlarınız varsayılan olarak yalnızca kendi cihazınızda durur. Flowy her gün cihazınıza bir yedek alır ve son 14 günü saklar. Yedekten geri getirmek eksik kayıtları ekler, hiçbir şeyi silmez. İsterseniz bilgisayarınızdaki bir klasöre de her gün yedek dosyası yazar (Chrome ve Edge'in masaüstü sürümlerinde).

Flowy'de ortak bir sunucu yok. Senkron isterseniz uygulamadaki sihirbazla kendi ücretsiz Supabase sunucunuzu yaklaşık 5 dakikada kurarsınız. Böylece kayıtlarınızı sizden başka kimse, Flowy'yi yapan kişi de dahil, göremez. Uçtan uca şifrelemeyi açarsanız sunucuda kayıtlarınızın yalnızca şifreli hali durur. Şifrelemenin göremediği birkaç şey var: sunucu kaç kayıt olduğunu, kayıtların ne zaman güncellendiğini ve kayıt türlerini (oturum, ayarlar gibi) yine görebilir. Cihazınızdaki kayıtlar da şifresizdir; cihazınızı kilitli tutmanız onları korur.

### Güncellemeler

Flowy size sormadan değişmez. Yeni sürüm çıkınca neyin değiştiğini görürsünüz, isterseniz güncellersiniz. İsterseniz Ayarlar → Hakkında'dan güncellemelerin kendiliğinden yapılmasını da seçebilirsiniz. Eski sürümlerin hepsi GitHub'daki [versions](versions/) klasöründe durur. Güvenlik için sitede yayınlanmıyorlar: eski bir sürümü kullanmak isterseniz dosyasını indirip bilgisayarınızda açabilirsiniz.

### Neden böyle

Flowy'de reklam yok, takip yok, kayıtlarınız kimseye satılmaz ve hep ücretsiz kalacak. Sizi kimseyle yarıştırmaz: sıralama tablosu da seri baskısı da yok. Hedef koymak, not yazmak, blok eklemek hep sizin seçiminiz. Verimlilik, rahatlık, özgürlük ve bir insan olarak değerli olduğunuzu, düşünüldüğünüzü hissetmek: Flowy'yi bu ihtiyaçlarınıza katkı olsun diye, sizin için FOSS olarak yayımlıyorum.

### Hikâye

Flowy, yüksek lisansımın ilk döneminde kendi çalışmam için yaptığım bir sayaç olarak başladı. İlk adı Akış'tı ve Claude'un içinde çalışıyordu. Flowtime yöntemini, yani ileri sayan bir sayacı ve molayı çalışılan süreye göre seçmeyi, kendime uydurmak istedim. Arkadaşlarım da kullanmak isteyince herkesin kendi kayıtlarına sahip olduğu açık kaynak bir uygulamaya dönüştü ve adı Flowy oldu.

### Kendinize göre değiştirin

Flowy tek bir dosya. `index.html` ve `AI-GUIDE.md` dosyalarını bir yapay zekâ asistanına verip ne istediğinizi yazabilirsiniz, örneğin "mor bir tema ekle" ya da "mola bitince kuş sesi çalsın". Size yeni bir `index.html` verir. Kendi Supabase sunucunuzu elle kurmak isterseniz adımlar `SUPABASE.md` dosyasında.

### Lisans ve katkı

Flowy özgür ve açık kaynak, lisansı [GPL-3.0](LICENSE). Kendiniz için istediğiniz gibi kullanabilir ve değiştirebilirsiniz. Başkalarına dağıtırsanız açık kaynak kalmasını ve emeği geçenlerin adlarının durmasını rica ediyorum. Lisans da bunu istiyor. Hata, fikir, çeviri ya da erişilebilirlik sorunu için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakabilirsiniz. Katkınız kabul edilirse adınız [CONTRIBUTORS.md](CONTRIBUTORS.md) dosyasına eklenir.

Ejderhalar temasındaki görseller kamu malı eski eserlerden alındı: Chen Rong, *Dokuz Ejderha* (1244); Ogata Gekkō, *Ryū shō ten* (1897); Aberdeen bestiyeri (12.–13. yy); Codex Telleriano-Remensis (16. yy); Theodoros Pelekanos, Ouroboros (1478).

---

## English

Flowy is a study timer that counts up. When you stop, it suggests a break based on how long you worked. It measures success by the minutes you really focused, not by the pages you finished.

### What you can do

- Start the timer and keep going while you're in flow. It won't stop you at minute 25.
- The main screen is simple: the timer, today's list, the first step, the later list and −5 / +5 fixes. Studying together, needs-and-feelings notes and the rest are added from Extras → Blocks, where you can also remove what you don't need. Flowy suggests one now and then, and stops asking if you say no.
- Set daily and weekly minute targets for each task, or hide targets completely.
- Plan your week day by day. Add class hours and estimated study time from ECTS.
- Write one sentence about what you did after each block. Export a text, Markdown or CSV report for any date range.
- Study with friends in the same room. Focusing or on a break, which task, how many minutes: everyone chooses what they share. The room stores nothing.
- If you like, turn on small research-based tools: what you'll do if something gets in the way, a mini WOOP in Plan, what you learned and how tired you are after a block, a long-break suggestion after long stretches, and a Pomodoro preset. The evidence behind them is in [docs/arastirma-odak-mola-planlama.md](docs/arastirma-odak-mola-planlama.md) (Turkish).
- Pick from 13 themes: wind, rainbow, night, forest, love, science, magic, dragons, sun-moon-truth and the four elements. Each has a short description.

### Accessibility

Text size, an easy-to-read font (Atkinson Hyperlegible), wider line spacing, high contrast, reduced motion and hiding targets are in Settings → Accessibility. If you use a screen reader, you hear when the timer starts, pauses and when a break begins. What we tested and what we haven't been able to test yet is in [ACCESSIBILITY.md](ACCESSIBILITY.md).

### Languages

Turkish, English, Kurmanji and Sorani are complete. Arabic, Persian, Azerbaijani, Armenian, Hebrew, Swahili, Hausa, Amharic, Yoruba, Somali, Zulu, Spanish, French, German, Portuguese, Russian, Chinese, Japanese, Korean, Hindi and Indonesian have the main screen, setup and settings headings translated. Anything missing shows in English. These translations are drafts made with Claude, and we'd love corrections. If you can add Zazaki, Laz, Circassian, Igbo, Oromo or another language, that would mean a lot. The files are in the `lang/` folder, and how to do it is in [CONTRIBUTING.md](CONTRIBUTING.md).

### How to open it

1. Open the address above in a browser.
2. Install it as an app on your phone or computer. The steps for your device are in the app under Settings → Devices.
3. To use it fully offline, go to Settings → About → Download offline version. Double-click the file.

### Your data

By default your data stays only on your own device. Flowy saves a backup on your device every day and keeps the last 14 days. Restoring a backup adds back anything missing and deletes nothing. If you like, it can also write a backup file to a folder on your computer every day (in the desktop versions of Chrome and Edge).

Flowy has no shared server. If you want sync, the in-app wizard helps you set up your own free Supabase server in about 5 minutes. That way nobody but you can see your data, not even the person who made Flowy. Turn on end-to-end encryption and the server only holds the encrypted form of your records. A few things encryption can't hide: the server can still see how many records there are, when they were updated, and their kind (sessions, settings). Records on your device are not encrypted; keeping your device locked protects them.

### Updates

Flowy doesn't change without asking you. When a new version comes out, you see what changed and update if you want. You can also choose automatic updates in Settings → About. Every older version stays in the [versions](versions/) folder on GitHub. For safety they aren't published on the site: to use an old version, download its file and open it on your computer.

### Why it works this way

Flowy has no ads and no tracking, your data is never sold, and it will stay free. It doesn't make you compete with anyone: there's no leaderboard and no streak pressure. Setting targets, writing notes and adding blocks are always your choice. Getting things done, ease, freedom, and feeling valued and cared for as a person: I'm publishing Flowy as FOSS for you, to help meet these needs.

### Story

Flowy started in the first term of my master's as a timer I made for my own studying. Its first name was Akış, and it ran inside Claude. I wanted to fit the Flowtime method to myself: a timer that counts up, and a break chosen by how long you worked. When friends wanted to use it too, it became an open source app where everyone owns their own data, and its name became Flowy.

### Make it your own

Flowy is one file. Give `index.html` and `AI-GUIDE.md` to an AI assistant and say what you want, for example "add a purple theme" or "play a bird sound when the break ends". It gives you a new `index.html`. If you want to set up your own Supabase server by hand, the steps are in `SUPABASE.md`.

### License and contributing

Flowy is free and open source under [GPL-3.0](LICENSE). Use and change it however you like for yourself. If you share it with others, please keep it open source and keep the names of everyone who worked on it. The license asks for this too. For bugs, ideas, translations or accessibility problems, see [CONTRIBUTING.md](CONTRIBUTING.md). If your contribution is merged, your name goes into [CONTRIBUTORS.md](CONTRIBUTORS.md).

The images in the Dragons theme come from public-domain artworks: Chen Rong, *Nine Dragons* (1244); Ogata Gekkō, *Ryū shō ten* (1897); the Aberdeen Bestiary (12th–13th c.); Codex Telleriano-Remensis (16th c.); Theodoros Pelekanos, Ouroboros (1478).

---

Alihan Ölçer · [CONTRIBUTORS.md](CONTRIBUTORS.md)
