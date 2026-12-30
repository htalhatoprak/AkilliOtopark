from textwrap import fill

from matplotlib.backends.backend_pdf import FigureCanvasPdf
from matplotlib.figure import Figure
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from raporlama.grafikler import gunluk_gelir_ciz, saatlik_yogunluk_ciz, tur_dagilimi_ciz


def ozet_satirlari(rapor):
    return [("Tarih aralığı", f"{rapor.baslangic:%d.%m.%Y} - {rapor.bitis:%d.%m.%Y}"),
            ("Toplam araç", rapor.arac_sayisi),
            ("Park geliri (TL)", round(rapor.park_geliri, 2)),
            ("Abonelik geliri (TL)", round(rapor.abonelik_geliri, 2)),
            ("Toplam gelir (TL)", round(rapor.toplam_gelir, 2)),
            ("Ortalama park süresi (saat)", round(rapor.ortalama_sure_saat, 2)),
            ("Ortalama doluluk oranı (%)", round(rapor.doluluk_orani, 1))]


def isletme_satirlari(isletme):
    alanlar = [("Otopark", "otopark_adi"), ("Adres", "adres"), ("Telefon", "telefon"), ("Yetkili", "yetkili")]
    return [(etiket, isletme[ad]) for etiket, ad in alanlar if isletme.get(ad)]


def _sayfa_doldur(sayfa, basliklar, satirlar):
    sayfa.append(basliklar)
    for hucre in sayfa[1]:
        hucre.font = Font(bold=True, color="FFFFFF")
        hucre.fill = PatternFill("solid", fgColor="1E293B")
    for satir in satirlar:
        sayfa.append(satir)
        for hucre in sayfa[sayfa.max_row]:
            if hucre.data_type == "f":
                hucre.data_type = "s"
            if hucre.is_date:
                hucre.number_format = "dd.mm.yyyy hh:mm" if hasattr(hucre.value, "hour") else "dd.mm.yyyy"
    for no, sutun in enumerate(sayfa.columns, 1):
        genislik = max(16 if hucre.is_date else len(str(hucre.value)) for hucre in sutun)
        sayfa.column_dimensions[get_column_letter(no)].width = genislik + 3
    sayfa.freeze_panes = "A2"


def excel_yaz(rapor, yol, isletme):
    kitap = Workbook()
    ozet = kitap.active
    ozet.title = "Özet"
    _sayfa_doldur(ozet, ["Bilgi", "Değer"], isletme_satirlari(isletme) + ozet_satirlari(rapor))
    _sayfa_doldur(kitap.create_sheet("Araç Kayıtları"),
                  ["Plaka", "Araç Sahibi", "Araç Türü", "Park Yeri", "Giriş", "Çıkış", "Park Süresi", "Ücret (TL)"],
                  [[k.plaka, k.arac_sahibi, k.arac_turu, k.park_yeri, k.giris_saati, k.cikis_saati,
                    k.park_suresi, k.ucret] for k in rapor.kayitlar])
    _sayfa_doldur(kitap.create_sheet("Abonelik Ödemeleri"),
                  ["Tarih", "Plaka", "Ad Soyad", "Abonelik Türü", "Tutar (TL)"],
                  [[o.tarih, o.plaka, o.ad_soyad, o.abonelik_turu, o.tutar] for o in rapor.odemeler])
    _sayfa_doldur(kitap.create_sheet("Günlük Gelir"), ["Tarih", "Gelir (TL)"],
                  [[gun, gelir] for gun, gelir in rapor.gunluk_gelirler().items()])
    kitap.save(yol)


def pdf_yaz(rapor, yol, isletme):
    figur = Figure(figsize=(8.27, 11.69), layout="constrained")
    figur.get_layout_engine().set(rect=(0.05, 0.04, 0.9, 0.92))
    FigureCanvasPdf(figur)
    ust, gelir, alt = figur.subfigures(3, 1, height_ratios=[1.1, 1.3, 1.2])

    ust.suptitle(fill(f"{isletme['otopark_adi']} - Otopark Raporu", 50),
                 fontsize=16, fontweight="bold", parse_math=False)
    eksen = ust.add_subplot(111)
    eksen.set_axis_off()
    iletisim = [fill(isletme[ad], 90) for ad in ("adres", "telefon") if isletme.get(ad)]
    eksen.set_title("\n".join(iletisim), fontsize=10, color="#475569", parse_math=False)
    tablo = eksen.table([[ad, str(deger)] for ad, deger in ozet_satirlari(rapor)],
                        loc="center", cellLoc="left", colWidths=[0.45, 0.4])
    tablo.auto_set_font_size(False)
    tablo.set_fontsize(10)
    tablo.scale(1, 1.6)

    gunluk_gelir_ciz(gelir, rapor)
    sol, sag = alt.subfigures(1, 2)
    saatlik_yogunluk_ciz(sol, rapor)
    tur_dagilimi_ciz(sag, rapor)
    if isletme.get("yetkili"):
        figur.text(0.95, 0.02, f"Yetkili: {isletme['yetkili']}", ha="right", fontsize=10, parse_math=False)
    figur.savefig(yol, format="pdf")
