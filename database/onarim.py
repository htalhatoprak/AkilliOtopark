from collections import defaultdict

from database.mongo_baglanti import mongodb
from models.zaman import sure_metni, sure_saniye


def yer_durumu_yaz(park_yeri, durum):
    mongodb.park_yerleri.update_one(
        {"park_yeri": park_yeri},
        {"$set": {"durum": durum, "rezerve_plaka": "", "rezerve_ad": "", "manuel": False}},
        upsert=True)


def tutarliligi_sagla():
    mesajlar = []

    for abone in list(mongodb.aboneler.find({"bekleyen_odeme": {"$exists": True}})):
        odeme = abone["bekleyen_odeme"]
        mongodb.abonelik_odemeleri.replace_one({"_id": odeme["_id"]}, odeme, upsert=True)
        mongodb.aboneler.update_one({"_id": abone["_id"]}, {"$unset": {"bekleyen_odeme": ""}})

    for arac in list(mongodb.araclar.find({})):
        if mongodb.gecmis.find_one({"plaka": arac.get("plaka"), "giris_saati": arac.get("giris_saati")}):
            mongodb.araclar.delete_one({"_id": arac["_id"]})
            yer_durumu_yaz(arac.get("park_yeri"), "Bos")

    araclar = defaultdict(list)
    for arac in mongodb.araclar.find({}):
        araclar[arac.get("park_yeri")].append(arac.get("plaka"))
    durumlar = {k.get("park_yeri"): k for k in mongodb.park_yerleri.find({})}

    for kayit in list(mongodb.gecmis.find({"park_suresi": {"$regex": "day"}})):
        yer = kayit.get("park_yeri")
        son = mongodb.gecmis.find_one({"park_yeri": yer}, sort=[("_id", -1)])
        durum = durumlar.get(yer, {})
        if (son["_id"] == kayit["_id"] and yer not in araclar
                and durum.get("durum") == "Dolu" and "manuel" not in durum):
            yer_durumu_yaz(yer, "Bos")
            mesajlar.append(f"{yer}: önceki sürümden dolu kalmıştı, boşaltıldı.")
        mongodb.gecmis.update_one({"_id": kayit["_id"]}, {"$set": {
            "park_suresi": sure_metni(sure_saniye(kayit["park_suresi"]))}})

    for yer, durum in durumlar.items():
        if durum.get("durum") == "Dolu" and durum.get("manuel") is False and yer not in araclar:
            yer_durumu_yaz(yer, "Bos")

    for yer, plakalar in araclar.items():
        if durumlar.get(yer, {}).get("durum") != "Dolu":
            yer_durumu_yaz(yer, "Dolu")
        if len(plakalar) > 1:
            mesajlar.append(f"{yer} için birden fazla araç kayıtlı: {', '.join(map(str, plakalar))}. "
                            "Yanlış olanın çıkışını yapın.")
    return mesajlar
