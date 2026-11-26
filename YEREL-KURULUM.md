# Projeyi kendi bilgisayarınıza taşıma (Windows)

Amaç: Claude'un sizin bilgisayarınızda çalışması; böylece Outlook'u açıp `info@dijimerbilisim.com`'dan e-posta taslağı oluşturabilmesi, onayınızla gönderebilmesi ve yanıtları okuyabilmesi.

## 1. Gerekli programlar (bir kez)

1. **Claude masaüstü uygulaması:** https://claude.ai/download → Windows sürümünü kurun, hesabınızla giriş yapın.
2. **Git:** https://git-scm.com/download/win → varsayılan ayarlarla kurun.
3. **Python 3:** https://www.python.org/downloads/ → kurulumun ilk ekranında **"Add python.exe to PATH"** kutusunu işaretleyin.
4. (İsteğe bağlı) **VS Code:** https://code.visualstudio.com → dosyalara göz atmak isterseniz. Claude'u VS Code içinde kullanmak isterseniz "Claude Code" eklentisini kurun.

## 2. Projeyi indirme

Başlat menüsünden **Git Bash**'i açın ve sırayla yazın:

```bash
cd ~/Documents
git clone https://github.com/suatalkann16/dijimer.git
cd dijimer
git checkout claude/dijimer-b2b-lead-generation-o7daj0
pip install openpyxl beautifulsoup4 lxml requests markdown
```

Proje `Belgeler\dijimer` klasörüne iner. GitHub şifre sorarsa tarayıcıda açılan pencereden GitHub hesabınızla giriş yapın.

## 3. Claude'u projede açma

1. Claude masaüstü uygulamasını açın → sol menüden **Code** bölümüne geçin.
2. Klasör olarak **Belgeler\dijimer**'i seçin (yerel / "Local" çalışma).
3. Claude, `CLAUDE.md` dosyasını otomatik okur: kuralları, mevcut durumu ve yapılacakları bilir.
4. İlk mesaj olarak şunu yazabilirsiniz:

> CLAUDE.md'yi oku. Önce Outlook'ta info@dijimerbilisim.com hesabının Gönderilmiş Öğeler klasörünü kontrol et; Dalga 1'den hangi firmalara e-posta gittiğini çıkar ve CRM'i güncelle. Sonra kalanlar için gözlemleri yeniden doğrula ve gönderim planını bana sun.

Claude bilgisayarınızda komut çalıştırmadan önce izin ister; Outlook ile ilgili ilk komutlarda "İzin ver" demeniz gerekir.

## 4. Outlook hazırlığı

- Klasik Outlook açık olsun (yeni Outlook uygulaması otomasyonu desteklemez).
- **Dosya → Seçenekler → Posta → İmzalar:** "E-posta hesabı" = `info@dijimerbilisim.com`, "Yeni iletiler" = **DİJİMER**.
- Hotmail hesabının Taslaklar klasöründe eski 20 Dalga 1 taslağı varsa silin.
- Natro'ya sorun: "dijimerbilisim.com için DKIM açık mı?" Kapalıysa açtırın.

## Bundan sonra

Yeni sektör araştırması, e-posta hazırlama, teklif ve takip işlerini o yerel oturumda Claude'a yaptırırsınız. Her e-posta dalgası için yine **sizin onayınız** gerekir; Claude onaydan sonra günde 6–8 e-postayı aralıklı gönderir ve gelen yanıtları size özetler.
