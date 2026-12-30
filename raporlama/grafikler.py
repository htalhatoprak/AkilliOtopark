def _bos_grafik(eksen):
    eksen.text(0.5, 0.5, "Seçilen tarih aralığında kayıt bulunamadı",
               ha="center", va="center", transform=eksen.transAxes, fontsize=9)
    eksen.set_axis_off()


def _sutun_grafigi(figur, etiketler, degerler, baslik, y_baslik, bicim):
    eksen = figur.add_subplot(111)
    if not any(degerler):
        _bos_grafik(eksen)
        return
    sutunlar = eksen.bar(range(len(degerler)), degerler, color="#2563EB", width=0.6,
                         edgecolor="#1E40AF", linewidth=0.8)
    if len(degerler) <= 7:
        eksen.bar_label(sutunlar, fmt=bicim, padding=4, fontsize=9)
    adim = -(-len(etiketler) // 8)
    eksen.set_xticks(range(0, len(etiketler), adim), etiketler[::adim])
    eksen.set_title(baslik, fontsize=11, fontweight="bold")
    eksen.set_ylabel(y_baslik, fontsize=9)
    eksen.grid(axis="y", linestyle="--", alpha=0.3)
    eksen.set_axisbelow(True)
    eksen.spines["top"].set_visible(False)
    eksen.spines["right"].set_visible(False)
    eksen.tick_params(labelsize=8)
    for etiket in eksen.get_xticklabels():
        etiket.set(rotation=30, ha="right")
    return eksen


def gunluk_gelir_ciz(figur, rapor):
    gelirler = rapor.gunluk_gelirler()
    _sutun_grafigi(figur, [f"{gun:%d.%m.%Y}" for gun in gelirler], list(gelirler.values()),
                   "Günlük Otopark Geliri", "Gelir (TL)", "%.0f TL")


def saatlik_yogunluk_ciz(figur, rapor):
    eksen = _sutun_grafigi(figur, [f"{saat:02d}:00" for saat in range(24)], rapor.saatlik_yogunluk(),
                           "Saatlere Göre Araç Girişi", "Araç sayısı", "%d")
    if eksen:
        eksen.yaxis.get_major_locator().set_params(integer=True)


def tur_dagilimi_ciz(figur, rapor):
    eksen = figur.add_subplot(111)
    dagilim = rapor.tur_dagilimi()
    if not dagilim:
        _bos_grafik(eksen)
        return
    eksen.pie(list(dagilim.values()), labels=list(dagilim), autopct="%1.1f%%", pctdistance=0.75, startangle=90,
              textprops={"fontsize": 9}, wedgeprops={"edgecolor": "white", "linewidth": 2})
    eksen.set_title("Araç Türlerine Göre Dağılım", fontsize=11, fontweight="bold")
