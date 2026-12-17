# Erişilebilirlik · Accessibility

[Türkçe](#türkçe) · [English](#english)

## Türkçe

Flowy'yi görme, okuma, dikkat ya da hareketle ilgili farklı ihtiyaçları olan insanların da rahatça kullanabilmesini istiyoruz. Hedefimiz WCAG 2.2 AA.

### Neler var

- Ayarlar → Erişilebilirlik: yazı boyutu (%90 ile %150 arası), Atkinson Hyperlegible yazı tipi, cihazın kendi yazı tipi, geniş satır aralığı, yüksek kontrast, hareketleri azaltma, hedefleri gizleme.
- Ekran okuyucular için: sayacın başlaması, duraklaması ve mola sesli bildirilir. Sayaç her saniye okunmaz.
- Cihazın "hareketi azalt", "kontrastı artır" ve Windows yüksek kontrast ayarlarına uyar.
- Klavyeyle kullanılabilmesine dikkat ediyoruz. Kısayollar Ayarlar → Kısayollar'da.
- Durumları sadece renkle değil, yazıyla da göstermeye çalışıyoruz.
- Arapça, Farsça, İbranice ve Soranî'de sayfa sağdan sola akar.

### Nasıl test ettik

- Her sürümde axe-core ile otomatik WCAG A ve AA kontrolü, açık ve koyu modda.
- 390 piksel genişlikte telefon görünümü ve %150 yazı boyutu.
- Klavyeyle gezinme.

### Henüz test edemediklerimiz

- Gerçek ekran okuyucular: VoiceOver (iPhone, Mac), TalkBack (Android), NVDA ve JAWS (Windows).
- Sesle kontrol ve anahtar (switch) erişimi.
- Engelli kullanıcılarla deneme. En çok bunu istiyoruz.

### Bildiğimiz eksikler

- Atkinson Hyperlegible yazı tipinde büyük "İ" harfi yok. O harf Lexend ile görünür.
- Türkçe ve İngilizce dışındaki çeviriler taslak.

Bir şey zor geldiyse ya da hiç çalışmadıysa, GitHub'da "Erişilebilirlik" şablonuyla yazarsanız çok sevinirim. Hangi cihaz ve yardımcı teknolojiyi kullandığınızı yazmanız, sorunu bulmamızı kolaylaştırır.

## English

We want Flowy to work well for people with different needs around seeing, reading, attention or movement. Our target is WCAG 2.2 AA.

### What's there

- Settings → Accessibility: text size (90% to 150%), the Atkinson Hyperlegible font, your device's own font, wider line spacing, high contrast, reduced motion, hiding targets.
- For screen readers: the timer starting, pausing and breaks are announced. The timer isn't read out every second.
- Follows your device's "reduce motion", "increase contrast" and Windows high contrast settings.
- We take care that it works with a keyboard. Shortcuts are in Settings → Shortcuts.
- We try to show states with text, not by color alone.
- In Arabic, Persian, Hebrew and Sorani the page flows right to left.

### How we tested

- Automatic WCAG A and AA checks with axe-core for every version, in light and dark mode.
- Phone layout at 390 pixels wide, and 150% text size.
- Keyboard navigation.

### What we haven't tested yet

- Real screen readers: VoiceOver (iPhone, Mac), TalkBack (Android), NVDA and JAWS (Windows).
- Voice control and switch access.
- Trying it with disabled users. This is what we'd like most.

### Known gaps

- The Atkinson Hyperlegible font has no capital "İ". That letter shows in Lexend.
- Translations other than Turkish and English are drafts.

If something was hard to use or didn't work, we'd be glad if you wrote it on GitHub with the "Accessibility" template. Telling us your device and assistive technology helps us find the problem.
