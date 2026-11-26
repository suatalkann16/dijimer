# Dijimer Bilişim – B2B Müşteri Kazanım Operasyonu

Bu depo, Dijimer Bilişim'in (Bursa, yazılım firması) sanayi/B2B firmalara kurumsal web sitesi ve dijital hizmet satışı için yürüttüğü müşteri araştırma, CRM, e-posta ve teklif çalışmalarını içerir. Kullanıcı (Dijimer) Türkçe konuşur; tüm yanıtlar Türkçe olmalı.

Bu oturum kullanıcının **kendi Windows bilgisayarında** çalışıyor. Outlook (klasik, masaüstü) bu bilgisayarda; e-postalar **yalnızca `info@dijimerbilisim.com`** hesabından gider. Outlook'ta ayrıca `suatalkann16@hotmail.com` hesabı da var: **ondan asla gönderim yapma, ona taslak kaydetme.**

## Mutlak kurallar

1. **Onaysız gönderim yok.** E-posta, WhatsApp, LinkedIn mesajı, arama yapılmaz. Kullanıcı bir dalgayı açıkça onaylarsa yalnızca o listedeki e-postalar gönderilir. Bir e-postanın onayı diğerlerini kapsamaz.
2. **Gönderim hızı:** günde en fazla 6–8 e-posta, aralıklı (ör. her gönderim arasında 3–10 dk). Toplu/tek seferde gönderim yok.
3. **Göndermeden önce gözlemi yeniden doğrula.** E-postalardaki "sitenizde şunu gördük" tespiti gönderimden en fazla 24 saat önce tekrar kontrol edilmeli. Firma düzeltmişse o e-posta gönderilmez, kullanıcıya bildirilir.
4. **Uydurma yok.** Firma bilgisi, referans, e-posta adresi, rakam tahminle yazılmaz. E-posta adresi yalnızca firmanın kendi sitesinde yayımlanmışsa "doğrulanmış" sayılır.
5. **"Çıkar" yanıtı** veren firma CRM'de "İletişim istemiyor" yapılır ve bir daha yazılmaz.
6. **Semsu Arıtma:** sitesinde saldırı izi var. Satış e-postasında güvenlik konusu **açılmaz**.
7. **Çevre Yapı demo sitesi:** Vercel projesine `dijimerbilisim.com` ya da `www` **eklenmez** (ana site restoran yazılımı; devre dışı kalır). Demo, firmanın onayı olmadan portföy olarak gösterilmez.
8. KVKK: genel kurumsal adresler (info@, bilgi@) tercih edilir; gereksiz kişisel veri toplanmaz.
9. Commit/push yalnızca kullanıcı isterse.

## Klasör yapısı

| Yol | İçerik |
|---|---|
| `rapor/TUR1_RAPOR.md` | Çevre teknolojileri sektörü Tur 1 raporu |
| `Dijimer_CRM_Cevre_Teknolojileri.xlsx` | CRM (Excel) – `tools/export_xlsx.py` ile üretilir |
| `data/crm_leads.csv/json` | CRM ham verisi (262 firma) |
| `data/manual.json` | Firma bazlı araştırma notları ve durum güncellemeleri (**CRM'i güncellemek için burayı düzenle**) |
| `data/audits.json`, `data/visual.json` | Teknik site denetimi ve görsel inceleme notları |
| `outreach/dalga1/epostalar.py` | **Dalga 1'in 20 e-postasının kaynak metni** (alıcı, konu, paragraflar) |
| `outreach/dalga1/outlook_taslak.py` | Outlook'ta taslak oluşturan PowerShell betiğini üretir |
| `outreach/dalga1/olustur.py` | .eml ve kurumsal HTML şablonlu sürümü üretir (kullanıcı **sade metni** tercih etti) |
| `outreach/dijimer_eposta_imzasi.*` | İmza görseli; Outlook'taki imzanın adı **DİJİMER** |
| `teklif-sablonu.md` | Evrensel teklif şablonu; `tools/teklif_pdf.py` ile PDF |
| `musteriler/<firma>/` | Firmaya özel dosyalar (devir notu, rapor, teklifler) |
| `tools/` | Araştırma/puanlama/CRM araçları (`docs/yontem.md`) |

CRM güncelleme akışı: `data/manual.json` düzenle → `python tools/build_crm.py` → `python tools/export_xlsx.py`.

## Mevcut durum (26.11.2026 itibarıyla)

**Dalga 1 – 20 e-posta (çevre teknolojileri):** metinler hazır (`outreach/dalga1/epostalar.py`), kullanıcı onayladı ama **gönderilip gönderilmediği belirsiz**. İlk iş: Outlook'ta info@ hesabının *Gönderilmiş Öğeler* klasörünü kontrol et, hangi firmalara gittiğini çıkar, CRM'i güncelle.
- Önceki bir betik 20 taslağı yanlışlıkla **hotmail hesabının Taslaklar** klasörüne kaydetti; silinmeleri gerekiyor (kullanıcıya teyit ettir).
- Kullanıcı **sade metin + DİJİMER imzası** biçimini seçti (kurumsal HTML şablon değil). Sonuna küçük gri "Çıkar" satırı eklenir.
- Dalga 1'den bilerek çıkarılanlar: Semsu, Akar Arıtım, TİTAŞ, Aktif Arıtma (gözlem geçersiz/hassas), TİDAP ve Emsa (doğrulanmış e-posta yok).
- **Açık soru:** Natro'da `dijimerbilisim.com` için DKIM açık mı? (E-postalar Natro Kurumsal E-posta, MX: kurumsaleposta.com. SPF ve DMARC p=none mevcut.) Gönderimden önce kullanıcıya sor.

**Çevre Yapı Arıtma (Bursa)** – ayrı ve sıcak fırsat, ayrıntı `musteriler/cevre-yapi/DEVIR-NOTU.md`:
- 20.11.2026'da info@ ve finans@cevre-yapi.com'a tanıtım e-postası gönderildi, yanıt bekleniyor.
- Demo: https://cevreyapi.dijimerbilisim.com (noindex). **~20.12.2026**'da olumlu dönüş yoksa kaldırılacak.
- **27–29.11.2026:** dönüş yoksa kısa hatırlatma ya da tanıdık üzerinden durum sorma (kullanıcı onayıyla).
- Olumlu dönüşte, kullanıcı "hazırla" deyince: 30.000 TL + KDV teklif, kapsam devir notunda; şablon `teklif-sablonu.md`, kayıt `musteriler/cevre-yapi/`.

**Bekleyen kullanıcı kararları:** teklif şablonundaki "ÖNERİ" değerleri (2 revizyon turu, 3 ay destek, 5 iş günü kabul, iptal koşulu); opsiyonel hizmet fiyatları (sitede sabit fiyat yok).

## Outlook otomasyonu (Windows)

- Klasik Outlook COM'u PowerShell ile: `New-Object -ComObject Outlook.Application` (açıksa `GetActiveObject`).
- Hesap: `Session.Accounts` içinde `SmtpAddress -eq 'info@dijimerbilisim.com'`; **bulunamazsa dur**, varsayılan hesaba düşme.
- Taslaklar: `$hesap.DeliveryStore.GetDefaultFolder(16)` (IMAP'ta klasör adıyla "Taslaklar"/"Drafts" ara) → `Items.Add(0)`; `SendUsingAccount = $hesap`.
- İmza: `GetInspector` erişimi varsayılan imzayı ekler (`_MailAutoSig`); gelmezse `%APPDATA%\Microsoft\Signatures\DİJİMER*.htm`.
- Gönderim yalnızca onaylı listeye, günlük limitle; her gönderim bir log dosyasına yazılır (mükerrer önleme), CRM'de "Gönderildi – tarih".
- Yanıtları info@ Gelen Kutusu'ndan okuyup sınıflandır (olumlu / olumsuz / çıkar / soru), kullanıcıya özetle; cevap yazmadan önce onay al.

## Dijimer bilgileri (dijimerbilisim.com'dan)

Hizmetler: restoran yazılımı Dijimer (QR menü, POS/adisyon, paket sipariş; 999 TL + KDV/ay), kurumsal web sitesi (sanayi/B2B; 7–21 iş günü; TR+EN; yönetim paneli; peşinat + teslimde kalan; alan adı/hosting hariç), özel yazılım/B2B sistemler, Google İşletme Profili (Google/Apple/Yandex), logo ve kurumsal kimlik. İletişim: 0538 370 11 79 · info@dijimerbilisim.com. Renkler: kırmızı #E53935, koyu #0F1115, mavi #1F5F8B; yazı tipi Plus Jakarta Sans. Kampanya fiyatı (standart kurumsal site): 40.000 TL + KDV; ilk e-postada fiyat yazılmaz.
