from pymongo.errors import PyMongoError

from database.mongo_baglanti import mongodb
from models.dogrulama import plaka_bicimle


def eski_plakalari_duzelt():
    alanlar = [(mongodb.araclar, "plaka"), (mongodb.aboneler, "plaka"), (mongodb.gecmis, "plaka"),
               (mongodb.abonelik_odemeleri, "plaka"), (mongodb.park_yerleri, "rezerve_plaka"),
               (mongodb.islemler, "bilgiler")]
    for koleksiyon, alan in alanlar:
        for kayit in list(koleksiyon.find({})):
            eski = kayit.get(alan)
            if not eski or (alan == "bilgiler" and not isinstance(eski, list)):
                continue
            yeni = [plaka_bicimle(str(eski[0]))] + eski[1:] if alan == "bilgiler" else plaka_bicimle(str(eski))
            if yeni != eski:
                try:
                    koleksiyon.update_one({"_id": kayit["_id"]}, {"$set": {alan: yeni}})
                except PyMongoError as hata:
                    print(f"Plaka düzeltilemedi ({eski}): {hata}")
