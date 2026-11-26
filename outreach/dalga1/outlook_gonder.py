#!/usr/bin/env python3
"""Dalga 1 için Outlook (klasik, Windows) GÖNDERİM betiği üretir: outlook/gonder.ps1

Güvenlik:
- -Onay verilmeden hiçbir e-posta gönderilmez (yalnızca liste gösterilir).
- Yalnızca info@dijimerbilisim.com hesabı; bulunamazsa durur.
- Bir çalıştırmada en fazla -Limit (varsayılan 6) e-posta, aralarında rastgele 3–8 dk bekleme.
- gonderim_log.csv + Gönderilmiş Öğeler kontrolüyle mükerrer gönderim engellenir.
- Yalnızca GONDERILECEK listesindeki numaralar gönderilir.
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from epostalar import EPOSTALAR, ORTAK_KAPANIS

# 26.11.2026 kontrolünde tespiti doğrulananlar
GONDERILECEK = ["01", "02", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18"]
# Yerel bilgisayardan son kontrol bekleyenler (doğrulanınca GONDERILECEK'e eklenir)
KONTROL_BEKLEYEN = {"03": "Aykosan – site reCAPTCHA gösterdi", "04": "AGT – bağlantı kurulamadı",
                    "19": "Girişim – bağlantı kurulamadı", "20": "Yeşil Çevre – site reCAPTCHA gösterdi"}

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "outlook")
os.makedirs(OUT, exist_ok=True)
CIKIS = ("Bu e-postayı firmanızın web sitesinde yayımlanan kurumsal iletişim adresine gönderdik. "
         "Tekrar e-posta almak istemezseniz “Çıkar” yazarak yanıtlamanız yeterli.")
STYLE = "font-family:Calibri,Arial,sans-serif;font-size:11pt;color:#222222;margin:0 0 11pt 0"


def para(x):
    return f'<p style="{STYLE}">{x if "<a " in x else html.escape(x)}</p>'


def govde(e):
    ps = list(e["p"]) + ([ORTAK_KAPANIS] if e.get("kapanis", True) else [])
    return para(e["selam"]) + "".join(para(x) for x in ps) + para("Saygılarımla,")


def q(s):
    return "'" + s.replace("'", "''") + "'"


kalemler = [f"  @{{ No={q(e['id'])}; Firma={q(e['firma'])}; Kime={q(e['alici'])}; Konu={q(e['konu'])}; Govde={q(govde(e))} }}"
            for e in EPOSTALAR if e["id"] in GONDERILECEK]

ps1 = r"""# Dijimer Bilişim – Dalga 1 Outlook GÖNDERİM betiği
# Kullanım (PowerShell, bu klasörde):
#   Önizleme (gönderMEZ):   powershell -ExecutionPolicy Bypass -File .\gonder.ps1
#   Gönderim:               powershell -ExecutionPolicy Bypass -File .\gonder.ps1 -Onay
#   Seçenekler:             -Limit 6  -MinDk 3  -MaxDk 8  -Sadece 06,12
param([switch]$Onay, [int]$Limit = 6, [int]$MinDk = 3, [int]$MaxDk = 8, [string[]]$Sadece = @())

$ErrorActionPreference = 'Stop'
$Hesap = 'info@dijimerbilisim.com'
$Cikis = __CIKIS__
$Log = Join-Path $PSScriptRoot 'gonderim_log.csv'

$Liste = @(
__KALEMLER__
)
if ($Sadece.Count -gt 0) { $Liste = $Liste | Where-Object { $Sadece -contains $_.No } }

# Daha once gonderilenler (log)
$gonderilmis = @{}
if (Test-Path $Log) { Import-Csv $Log -Delimiter ';' | ForEach-Object { $gonderilmis[$_.Kime + '|' + $_.Konu] = $true } }

try { $ol = [Runtime.InteropServices.Marshal]::GetActiveObject('Outlook.Application') }
catch { $ol = New-Object -ComObject Outlook.Application }

$hesapObj = $null
foreach ($a in $ol.Session.Accounts) { if ($a.SmtpAddress -ieq $Hesap) { $hesapObj = $a } }
if (-not $hesapObj) {
  Write-Host "HATA: $Hesap hesabi bulunamadi. Hicbir e-posta gonderilmedi." -ForegroundColor Red
  foreach ($a in $ol.Session.Accounts) { Write-Host ("  - {0}" -f $a.SmtpAddress) }
  exit 1
}
$store = $hesapObj.DeliveryStore
$taslak = $null; $giden = $null
try { $taslak = $store.GetDefaultFolder(16) } catch {}
try { $giden = $store.GetDefaultFolder(5) } catch {}
if (-not $taslak) { try { foreach ($f in $store.GetRootFolder().Folders) { if ($f.Name -in @('Taslaklar','Drafts')) { $taslak = $f } } } catch {} }
if (-not $taslak) { Write-Host 'HATA: info@ hesabinin Taslaklar klasoru bulunamadi.' -ForegroundColor Red; exit 1 }

# Gonderilmis Ogeler'de ayni alici+konu varsa da atla
if ($giden) {
  foreach ($it in $giden.Items) { try { $gonderilmis[$it.To + '|' + $it.Subject] = $true } catch {} }
}

$kuyruk = @($Liste | Where-Object { -not $gonderilmis.ContainsKey($_.Kime + '|' + $_.Konu) })
Write-Host ("Hesap: {0}" -f $hesapObj.SmtpAddress) -ForegroundColor Cyan
Write-Host ("Gonderilecek kuyrukta: {0} e-posta (bu calistirmada en fazla {1})" -f $kuyruk.Count, $Limit) -ForegroundColor Cyan
$kuyruk | Select-Object -First $Limit | ForEach-Object { Write-Host ("  [{0}] {1} -> {2}" -f $_.No, $_.Firma, $_.Kime) }

if (-not $Onay) { Write-Host 'ONIZLEME: -Onay verilmedigi icin hicbir e-posta gonderilmedi.' -ForegroundColor Yellow; exit 0 }

if (-not (Test-Path $Log)) { 'Tarih;No;Firma;Kime;Konu' | Out-File $Log -Encoding utf8 }
$n = 0
foreach ($m in ($kuyruk | Select-Object -First $Limit)) {
  if ($n -gt 0) {
    $bekle = Get-Random -Minimum ($MinDk * 60) -Maximum ($MaxDk * 60 + 1)
    Write-Host ("  {0} sn bekleniyor..." -f $bekle) -ForegroundColor DarkGray
    Start-Sleep -Seconds $bekle
  }
  $mail = $taslak.Items.Add(0)
  $mail.SendUsingAccount = $hesapObj
  $mail.To = $m.Kime
  $mail.Subject = $m.Konu
  $null = $mail.GetInspector          # info@ hesabinin varsayilan imzasi (DIJIMER)
  $h = $mail.HTMLBody
  if ($h -notmatch '_MailAutoSig') {
    Write-Host 'HATA: DIJIMER imzasi eklenmedi (info@ hesabi icin "Yeni iletiler" imzasi ayarli degil). Gonderim durduruldu.' -ForegroundColor Red
    $mail.Delete(); exit 1
  }
  $cikisHtml = '<p style="font-family:Calibri,Arial,sans-serif;font-size:8.5pt;color:#888888;margin:14pt 0 0 0">' + $Cikis + '</p>'
  $i = $h.IndexOf('<body', [StringComparison]::OrdinalIgnoreCase); $j = $h.IndexOf('>', $i) + 1
  $h = $h.Substring(0, $j) + $m.Govde + $h.Substring($j)
  $k = $h.LastIndexOf('</body>', [StringComparison]::OrdinalIgnoreCase)
  $h = $h.Substring(0, $k) + $cikisHtml + $h.Substring($k)
  $mail.HTMLBody = $h
  $mail.Send()
  ('{0};{1};{2};{3};{4}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm'), $m.No, $m.Firma, $m.Kime, $m.Konu) | Out-File $Log -Append -Encoding utf8
  $n++
  Write-Host ("  [{0}] GONDERILDI -> {1}" -f $m.No, $m.Kime) -ForegroundColor Green
}
Write-Host ("Bitti: {0} e-posta gonderildi. Kalan: {1}" -f $n, ($kuyruk.Count - $n)) -ForegroundColor Green
""".replace("__CIKIS__", q(CIKIS)).replace("__KALEMLER__", "\n".join(kalemler))

open(os.path.join(OUT, "gonder.ps1"), "w", encoding="utf-8-sig", newline="\r\n").write(ps1)
print("hazır:", os.path.join(OUT, "gonder.ps1"), "-", len(kalemler), "e-posta; kontrol bekleyen:", ", ".join(KONTROL_BEKLEYEN))
