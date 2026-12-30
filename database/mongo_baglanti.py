from pymongo import MongoClient, ASCENDING
from pymongo.errors import PyMongoError

class MongoDBBaglanti:
    def __init__(self, uri="mongodb://localhost:27017/"):
        self.client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        self.db = self.client["akilli_otopark"]
        self.araclar = self.db["araclar"]
        self.park_yerleri = self.db["park_yerleri"]
        self.aboneler = self.db["aboneler"]
        self.gecmis = self.db["gecmis"]
        self.ayarlar = self.db["ayarlar"]
        self.islemler = self.db["islemler"]
        self.abonelik_odemeleri = self.db["abonelik_odemeleri"]

    def baglantiyi_kontrol_et(self):
        try:
            self.client.admin.command("ping")
            return True
        except PyMongoError as hata:
            print(f"MongoDB bağlantı hatası: {hata}")
            return False

    def indeksleri_olustur(self):
        for koleksiyon, alan in ((self.araclar, "plaka"), (self.araclar, "park_yeri"), (self.aboneler, "plaka")):
            try:
                koleksiyon.create_index([(alan, ASCENDING)], unique=True, sparse=True)
            except PyMongoError as hata:
                print(f"İndeks oluşturulamadı ({koleksiyon.name}.{alan}): {hata}")

    def baglantiyi_kapat(self):
        self.client.close()

mongodb = MongoDBBaglanti()
