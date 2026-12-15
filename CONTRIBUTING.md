# Katkı · Contributing

[Türkçe](#türkçe) · [English](#english)

## Türkçe

Flowy'ye katkı vermek istemene çok sevindim. Bir hata, bir fikir, bir çeviri ya da erişilebilirlik sorunu: hepsi değerli.

### Nasıl yazılır

GitHub'da Issues → New issue'ya bas ve sana uyan şablonu seç: Hata, Fikir, Çeviri ya da Erişilebilirlik. Ne gördüğünü ve ne olmasını beklediğini yazman yeterli. Ekran görüntüsü varsa daha da kolay olur.

### Çeviri

1. `lang/` klasöründen kendi dilinin dosyasını aç. Dosya yoksa `lang/es.json` dosyasını kopyalayıp dil koduyla adlandır (örneğin `zza.json`).
2. Her satırda solda bir anahtar, sağda metin var. Sadece metni değiştir. `{0}` ve `{1}` gibi yerler sayılar için, onları olduğu gibi bırak.
3. Yeni bir dil eklediysen `index.html` içinde `LANGS` listesine dilin kodunu ve kendi dilindeki adını ekle. Sağdan sola yazılan bir dilse `RTL` listesine de ekle.
4. Pull Request gönder ya da dosyayı bir Issue'ya ekle.

Kod yazmak zorunda değilsin. Sadece "şu kelime yanlış, doğrusu bu" demen de çok işe yarar.

### Kod

Flowy tek bir `index.html` dosyası. Yapısı `AI-GUIDE.md` dosyasında anlatılıyor. Değişiklik yaptıysan açık ve koyu modda, telefonda ve bir de sağdan sola bir dilde (Arapça) dener misin?

### Birlikte

Burada herkesin rahat hissetmesini istiyorum. Bir şey seni rahatsız ederse bana yaz, birlikte konuşalım.

## English

I'm really glad you want to contribute to Flowy. A bug, an idea, a translation or an accessibility problem: all of it matters.

### How to write to us

On GitHub, press Issues → New issue and pick the template that fits: Bug, Idea, Translation or Accessibility. Writing what you saw and what you expected is enough. A screenshot makes it even easier.

### Translation

1. Open your language's file in the `lang/` folder. If there isn't one, copy `lang/es.json` and name it with your language code (for example `zza.json`).
2. Each line has a key on the left and text on the right. Only change the text. Places like `{0}` and `{1}` are for numbers, so leave them as they are.
3. If you added a new language, add its code and its name in your language to the `LANGS` list in `index.html`. If it's written right to left, add it to the `RTL` list too.
4. Send a pull request or attach the file to an issue.

You don't have to write code. Just saying "this word is wrong, the right one is this" helps a lot.

### Code

Flowy is a single `index.html` file. Its structure is explained in `AI-GUIDE.md`. If you changed something, could you try it in light and dark mode, on a phone, and in one right-to-left language (Arabic)?

### Together

I want everyone to feel at ease here. If something bothers you, write to me and we'll talk it through.
