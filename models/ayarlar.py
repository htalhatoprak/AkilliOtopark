VARSAYILAN = {
    "otopark_adi": "Akıllı Otopark", "telefon": "", "adres": "", "yetkili": "",
    "ilk_saat": 100, "sonraki_saat": 35, "gunluk_maksimum": 300,
    "katsayilar": {"Otomobil": 1.0, "Motosiklet": 0.7, "Kamyonet": 1.3, "Kamyon": 1.5},
    "abonelik": {"Aylık": 2500, "3 Aylık": 7000, "6 Aylık": 13000, "Yıllık": 24000},
    "tema": "Açık Tema", "varsayilan_ekran": "Ana Sayfa"
}


def abonelik_tarifesi(ayarlar, abonelik_turu):
    return float({**VARSAYILAN["abonelik"], **ayarlar.get("abonelik", {})}[abonelik_turu])
