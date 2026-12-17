# Güvenlik · Security

## Türkçe

Flowy'de bir güvenlik açığı bulduysanız çok teşekkür ederim. Herkese açık bir issue yerine, GitHub'da bu deponun **Security** sekmesindeki **Report a vulnerability** düğmesiyle gizli olarak bildirir misiniz? Böylece düzeltme çıkmadan açık herkesçe görünmez.

Ne gördüğünüzü, hangi adımlarla tekrarlanabildiğini ve hangi sürümde (Ayarlar → Hakkında'da yazar) olduğunu yazmanız işimi çok kolaylaştırır.

Flowy'nin güvenlik tasarımı kısaca:
- Ortak sunucu yok. Eşitleme her kişinin kendi Supabase projesinde, satır düzeyi güvenlikle (herkes yalnızca kendi satırlarını görür).
- Uçtan uca şifreleme isteğe bağlı: AES-GCM, PBKDF2 (600.000 tur), anahtar cihazda dışarı çıkarılamaz biçimde durur.
- Aktarma bağlantısı kayıtları adresin `#` sonrasında taşır; bu kısım hiçbir sunucuya, GitHub'a da gönderilmez. Açılınca önce sorulur, sonra adres çubuğundan silinir.
- Sayfa yalnızca kendi betiğini çalıştırır (CSP, betik hash'i). Yedekten, sunucudan, odadan ve çeviri dosyalarından gelen veri temizlenir.

## English

If you found a security problem in Flowy, thank you. Instead of a public issue, could you report it privately with the **Report a vulnerability** button under this repository's **Security** tab on GitHub? That way the problem isn't public before a fix is out.

Writing what you saw, the steps to reproduce it and the version (shown in Settings → About) helps a lot.

Flowy's security design in short:
- The transfer link carries your records after the `#` in the address; that part is never sent to any server, GitHub included. Flowy asks before importing and then clears it from the address bar.
- No shared server. Sync runs on each person's own Supabase project with row-level security (everyone sees only their own rows).
- End-to-end encryption is optional: AES-GCM, PBKDF2 (600,000 rounds), and the key is kept on the device in a non-extractable form.
- The page runs only its own script (CSP with a script hash). Data from backups, the server, rooms and translation files is sanitized.
