import re

_H = "[A-PR-VYZ]"
_PLAKA = re.compile(rf"(0[1-9]|[1-7][0-9]|8[01])({_H}[0-9]{{4,5}}|{_H}{{2}}[0-9]{{3,4}}|{_H}{{3}}[0-9]{{2,3}})")
_ARAMA_HARFLERI = str.maketrans("İIıÇçĞğÖöŞşÜü", "iiiccggoossuu")


def plaka_gecerli(plaka):
    return _PLAKA.fullmatch(plaka_sadelestir(plaka)) is not None


def yabanci_plaka_olabilir(plaka):
    sade = plaka_sadelestir(plaka).replace("-", "")
    return re.fullmatch(r"(?=.*[0-9])[A-Z0-9]{4,10}", sade) is not None


def telefon_gecerli(telefon):
    return re.fullmatch(r"0[0-9]{10}", telefon) is not None


def cep_telefonu_gecerli(telefon):
    return re.fullmatch(r"05[0-9]{9}", telefon) is not None


def ad_gecerli(ad):
    harf_sayisi = sum(h.isalpha() for h in ad)
    return 2 <= harf_sayisi and len(ad) <= 60 and all(h.isalpha() or h in " .'-" for h in ad)


def plaka_bicimle(plaka):
    metin = plaka.strip().replace("İ", "I").upper()
    parcalar = re.fullmatch(r"([0-9]{2})([A-Z]+)([0-9]+)", "".join(metin.split()))
    return " ".join(parcalar.groups()) if parcalar else metin


def plaka_sadelestir(plaka):
    return "".join(plaka.split()).replace("İ", "I").upper()


def ayni_plaka(birinci, ikinci):
    return bool(birinci) and plaka_sadelestir(birinci) == plaka_sadelestir(ikinci)


def turkce_sira(metin):
    alfabe = "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ"
    buyuk = metin.replace("i", "İ").replace("ı", "I").upper()
    return "".join(chr(1000 + alfabe.index(h)) if h in alfabe else h for h in buyuk)


def arama_sadelestir(metin):
    return metin.translate(_ARAMA_HARFLERI).lower().strip()


def aramada_var(aranan, metin):
    return "".join(arama_sadelestir(aranan).split()) in "".join(arama_sadelestir(metin).split())
