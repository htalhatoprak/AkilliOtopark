import re
from datetime import date, datetime

ZAMAN_BICIMI = "%d.%m.%Y %H:%M:%S"
_SURE = re.compile(r"(?:(-?\d+)\s*(?:days?|gün)\s*,?\s*)?(\d+):(\d+):(\d+)")


def zaman_coz(metin):
    return datetime.strptime(str(metin), ZAMAN_BICIMI)


def zaman_metni(zaman):
    return zaman.strftime(ZAMAN_BICIMI)


def sure_metni(saniye):
    gun, kalan = divmod(max(int(saniye), 0), 24 * 3600)
    metin = f"{kalan // 3600}:{kalan % 3600 // 60:02d}:{kalan % 60:02d}"
    return f"{gun} gün {metin}" if gun else metin


def sure_saniye(metin):
    eslesme = _SURE.fullmatch(str(metin).strip())
    if not eslesme:
        return 0
    gun, saat, dakika, saniye = (int(p or 0) for p in eslesme.groups())
    return max(gun * 24 * 3600 + saat * 3600 + dakika * 60 + saniye, 0)


def tarih_coz(deger):
    if isinstance(deger, datetime):
        return deger.date()
    if isinstance(deger, date):
        return deger
    return date.fromisoformat(deger)
