# Flowy

Flowy is a study timer that counts up. When you stop, it suggests a break based on how long you worked. It tracks minutes of focus per task, not pages or checkboxes.

English below.

Open it in a browser: https://alihanolcer.github.io/flowy/

## Ne yapar?

- Sayaç ileri sayar. 25. dakikada seni durdurmaz.
- Durduğunda, ne kadar çalıştıysan ona göre bir mola önerir.
- Her görev için günlük ve haftalık dakika hedefi koyarsın. Hedefi aşan süre ayrı renkte görünür.
- Hafta düzeninde gün gün plan, ders saatleri ve ECTS'den tahmini çalışma süresi var.
- Her bloğun sonunda ne yaptığını bir cümleyle yazabilirsin. İstediğin tarih aralığı için rapor alırsın (metin, Markdown ya da CSV).
- Çalışırken aklına gelen bir şeyi "park et" kutusuna yazıp işine dönersin.
- İsteğe bağlı zorluk seviyesi: fazla çalıştığın süre haftanın kalanına ya da ertesi güne geçebilir.
- Birkaç tema, kendi renklerin, Türkçe ve İngilizce.

## Nasıl kullanılır

Üç yol var, üçü de ücretsiz:

1. **Tarayıcıda:** https://alihanolcer.github.io/flowy/ adresini aç.
2. **Telefona uygulama gibi:** Aynı adresi aç. iPhone'da Safari'de Paylaş → Ana Ekrana Ekle, Android'de Chrome'da ⋮ → Ana ekrana ekle. Bir kez açtıktan sonra internetsiz de çalışır.
3. **Tek dosya, tamamen çevrimdışı:** Uygulamada Ayarlar → Hakkında → Çevrimdışı sürümü indir, ya da buradan `index.html` dosyasını indir. Çift tıklayınca açılır.

## Kurulum yok

`index.html` dosyasını indirip çift tıkla. İnternet, hesap ya da kurulum gerekmez. Kayıtların kendi tarayıcında durur ve hiçbir yere gönderilmez. Yedek için: Ayarlar → Kayıt ve yedek → JSON indir.

## Cihazlar arası eşitleme (isteğe bağlı)

Ayarlar → Gelişmiş ayarlar → Kayıt ve yedek → Hesap aç. Giriş yaparsan telefonla bilgisayar arasında kayıtların eşitlenir.

Sunucuda herkes yalnızca kendi satırlarını görebilir (Supabase Row Level Security). Uçtan uca şifrelemeyi açarsan kayıtlar cihazından çıkmadan senin parolanla şifrelenir ve sunucuda sadece şifreli hali durur. Parolayı unutursan sunucudaki kopya açılamaz, cihazındaki kopya kalır. Giriş yapmazsan hiçbir şey gönderilmez.

## Kendine göre değiştirmek

Flowy tek bir dosya, bu yüzden bir yapay zekâ asistanıyla değiştirmesi kolay. `index.html` ile `AI-GUIDE.md` dosyalarını sohbete yükle ve ne istediğini düz bir dille yaz. Örnek istekler:

- "Varsayılan görevleri Anatomi, Fizyoloji ve İngilizce yap."
- "Mor tonlarında sakin bir tema ekle."
- "Mola bitince kısa bir kuş sesi çalsın."

Sana yeni bir `index.html` verir. Beğenmezsen eskisi duruyor. `AI-GUIDE.md` dosyası yapay zekâya kodun haritasını verir, böylece neyi nerede değiştireceğini bilir.

## Paylaşmak ve katkı

Flowy özgür ve açık kaynak ([GPL-3.0](LICENSE)). Kendin için istediğin gibi kullan ve değiştir. Başkalarına dağıtırsan açık kaynak kalmasını ve emeği geçenlerin adlarının durmasını rica ediyorum, lisans da bunu istiyor.

Bir hata, fikir ya da düzeltme için Issues sekmesine yazabilir veya Pull Request gönderebilirsin. Katkın kabul edilirse adın [CONTRIBUTORS.md](CONTRIBUTORS.md) dosyasına eklenir.

Molalar ve hedefler hangi araştırmalara dayanıyor, uygulamada Ayarlar → Araştırmalar bölümünde listeli.

---

## English

Flowy counts up while you work. When you stop, it suggests a break sized to how long you focused. It measures minutes of focus per task, and keeps a log you can export as text, Markdown or CSV.

Download `index.html` and open it. No install, no account, works offline, and your data stays in your browser. Optional sync between devices uses Supabase with row-level security and optional end-to-end encryption.

To change it, give `index.html` and `AI-GUIDE.md` to any AI assistant and describe what you want.

License: GPL-3.0. Use and modify it however you like. If you distribute it, keep it open source and keep the credits. Issues and pull requests are welcome.

Made by Alihan Ölçer. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
