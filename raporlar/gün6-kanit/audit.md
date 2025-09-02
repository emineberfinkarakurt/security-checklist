# Security Checklist Raporu

- Toplam denetim: **4**
- Başarılı: **3**, Başarısız: **1**

| Kod | Başlık | Durum | Önem | Mesaj |
|---|---|---|---|---|
| Py002 | Virtualenv aktifliği | ✅ Geçti | medium | Sanal ortam aktif. |
| Py003 | pip-audit zafiyet taraması | ❌ Kaldı | high | 2 paket zafiyeti bulundu. |
| Sys001 | Disk boş alan eşiği | ✅ Geçti | low | Boş alan %60.4 (eşik %10.0). |
| OS002 | Admin/Root yetkisi | ✅ Geçti | low | Süreç normal kullanıcı yetkisinde. |