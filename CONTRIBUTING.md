# Katkı · Contributing

[Türkçe](#türkçe) · [English](#english)

## Türkçe

Flowy'ye katkı vermek istemenize çok sevindim. Bir hata, bir fikir, bir çeviri ya da erişilebilirlik sorunu: hepsi değerli.

### Nasıl yazılır

GitHub'da Issues → New issue'ya basıp size uyan şablonu seçin: Hata, Fikir, Çeviri ya da Erişilebilirlik. Ne gördüğünüzü ve ne olmasını beklediğinizi yazmanız yeterli. Ekran görüntüsü varsa daha da kolay olur.

### Çeviri

Ayrıntılar ve Weblate için `TRANSLATING.md` dosyasına bakın.

1. `lang/` klasöründen kendi dilinizin dosyasını açın. Dosya yoksa `lang/es.json` dosyasını kopyalayıp dil koduyla adlandırın (örneğin `zza.json`).
2. Her satırda solda bir anahtar, sağda metin var. Sadece metni değiştirin. `{0}` ve `{1}` gibi yerler sayılar için, onları olduğu gibi bırakın.
3. Yeni bir dil eklediyseniz `index.html` içinde `LANGS` listesine dilin kodunu ve kendi dilindeki adını ekleyin. Sağdan sola yazılan bir dilse `RTL` listesine de ekleyin.
4. Pull Request gönderin ya da dosyayı bir Issue'ya ekleyin.

Kod yazmak zorunda değilsiniz. Sadece "şu kelimenin yerine bunu öneriyorum" yazmanız da çok işe yarar.

### Kod

Flowy tek bir `index.html` dosyası. Yapısı `AI-GUIDE.md` dosyasında anlatılıyor. Değişiklik yaptıysanız açık ve koyu modda, telefonda ve bir de sağdan sola bir dilde (Arapça) dener misiniz? Bir kez `git config core.hooksPath tools/hooks` çalıştırırsanız her commit'te güvenlik özeti (CSP) ve çeviri kaynağı kendiliğinden güncellenir. `node tools/check.mjs` hızlı kontrolleri yapar. Güvenlik açığı bulduysanız lütfen [SECURITY.md](SECURITY.md) dosyasına bakın.

### Birlikte

Burada herkesin rahat ve güvende hissetmesini istiyorum. Bir şey size zor geldiyse ya da rahat hissetmediyseniz bana yazın, birlikte konuşalım.

## English

I'm really glad you want to contribute to Flowy. A bug, an idea, a translation or an accessibility problem: all of it matters.

### How to write to us

On GitHub, press Issues → New issue and pick the template that fits: Bug, Idea, Translation or Accessibility. Writing what you saw and what you expected is enough. A screenshot makes it even easier.

### Translation

See `TRANSLATING.md` for details and Weblate.

1. Open your language's file in the `lang/` folder. If there isn't one, copy `lang/es.json` and name it with your language code (for example `zza.json`).
2. Each line has a key on the left and text on the right. Only change the text. Places like `{0}` and `{1}` are for numbers, so leave them as they are.
3. If you added a new language, add its code and its name in your language to the `LANGS` list in `index.html`. If it's written right to left, add it to the `RTL` list too.
4. Send a pull request or attach the file to an issue.

You don't have to write code. Just writing "I'd suggest this word instead of that one" helps a lot.

### Code

Flowy is a single `index.html` file. Its structure is explained in `AI-GUIDE.md`. If you changed something, could you try it in light and dark mode, on a phone, and in one right-to-left language (Arabic)? Run `git config core.hooksPath tools/hooks` once and every commit refreshes the security hash (CSP) and the translation source by itself. `node tools/check.mjs` runs the quick checks. If you found a security problem, please see [SECURITY.md](SECURITY.md).

### Together

I want everyone to feel at ease and safe here. If something was hard for you or you didn't feel at ease, write to me and we'll talk it through.
