from bson import ObjectId
from pymongo.errors import PyMongoError

from database.mongo_baglanti import mongodb
from models.abone import Abone, AbonelikOdemesi
from models.arac import Arac
from models.dogrulama import ayni_plaka
from models.gecmis_kaydi import GecmisKaydi
from models.park_yeri import ParkYeri


class Depo:
    model = None

    def __init__(self, koleksiyon):
        self.koleksiyon = koleksiyon

    def listele(self, sorgu=None):
        nesneler, hatalilar = [], []
        for belge in self.koleksiyon.find(sorgu or {}).sort("_id", 1):
            try:
                nesneler.append(self.model.belgeden(belge))
            except (KeyError, TypeError, ValueError):
                hatalilar.append(str(belge.get("plaka", "?")))
        return nesneler, hatalilar


class AracDeposu(Depo):
    model = Arac

    def ekle(self, arac):
        self.koleksiyon.insert_one(arac.belge())

    def guncelle(self, eski, yeni):
        sonuc = self.koleksiyon.replace_one(self._anahtar(eski), yeni.belge())
        return sonuc.matched_count == 1

    def iceride_mi(self, arac):
        return self.koleksiyon.find_one(self._anahtar(arac)) is not None

    def plaka_iceride_mi(self, plaka):
        return any(ayni_plaka(plaka, str(belge.get("plaka", ""))) for belge in self.koleksiyon.find({}))

    def yerde_arac_var_mi(self, park_yeri):
        return self.koleksiyon.find_one({"park_yeri": park_yeri}) is not None

    def yerdeki_araclar(self, park_yeri):
        return self.listele({"park_yeri": park_yeri})[0]

    def cikis_yap(self, arac, gecmis_kaydi):
        gecmis_deposu.kaydet(gecmis_kaydi)
        try:
            self.koleksiyon.delete_one(self._anahtar(arac))
        except PyMongoError:
            try:
                gecmis_deposu.sil(gecmis_kaydi)
            except PyMongoError:
                pass
            raise

    @staticmethod
    def _anahtar(arac):
        belge = arac.belge()
        return {"plaka": belge["plaka"], "giris_saati": belge["giris_saati"]}


class GecmisDeposu(Depo):
    model = GecmisKaydi

    def kaydet(self, kayit):
        self.koleksiyon.replace_one(self._anahtar(kayit), kayit.belge(), upsert=True)

    def sil(self, kayit):
        self.koleksiyon.delete_one(self._anahtar(kayit))

    @staticmethod
    def _anahtar(kayit):
        belge = kayit.belge()
        return {"plaka": belge["plaka"], "giris_saati": belge["giris_saati"]}


class ParkYeriDeposu(Depo):
    model = ParkYeri

    def getir(self, ad):
        belge = self.koleksiyon.find_one({"park_yeri": ad})
        return ParkYeri.belgeden(belge) if belge else ParkYeri(ad)

    def kaydet(self, yer):
        self.koleksiyon.update_one({"park_yeri": yer.ad}, {"$set": yer.belge()}, upsert=True)


class OdemeDeposu(Depo):
    model = AbonelikOdemesi

    def aralik(self, baslangic, bitis):
        return self.listele({"tarih": {"$gte": str(baslangic), "$lte": str(bitis)}})[0]

    def aboneninkiler(self, plaka):
        return sorted(self.listele({"plaka": plaka})[0], key=lambda o: o.tarih, reverse=True)

    def plaka_degistir(self, eski, yeni):
        self.koleksiyon.update_many({"plaka": eski}, {"$set": {"plaka": yeni}})


class AboneDeposu(Depo):
    model = Abone

    def guncelle(self, eski_plaka, abone):
        self.koleksiyon.replace_one({"plaka": eski_plaka}, abone.belge(), upsert=True)

    def bilgileri_guncelle(self, eski, yeni):
        self.guncelle(eski.plaka, yeni)
        if eski.plaka == yeni.plaka:
            return
        try:
            odeme_deposu.plaka_degistir(eski.plaka, yeni.plaka)
        except PyMongoError:
            try:
                self.guncelle(yeni.plaka, eski)
            except PyMongoError:
                pass
            raise

    def sil(self, abone):
        self.koleksiyon.delete_one({"plaka": abone.plaka})

    def odemeyle_kaydet(self, abone, odeme, eski=None):
        odeme_belgesi = {"_id": ObjectId(), **odeme.belge()}
        belge = {**abone.belge(), "bekleyen_odeme": odeme_belgesi}
        anahtar = {"plaka": abone.plaka}

        if eski is None:
            self.koleksiyon.insert_one(belge)
        elif self.koleksiyon.replace_one(anahtar, belge).matched_count == 0:
            return False

        try:
            odeme_deposu.koleksiyon.insert_one(odeme_belgesi)
        except PyMongoError:
            try:
                if eski is None:
                    self.sil(abone)
                else:
                    self.guncelle(eski.plaka, eski)
            except PyMongoError:
                pass
            raise

        try:
            self.koleksiyon.update_one(anahtar, {"$unset": {"bekleyen_odeme": ""}})
        except PyMongoError:
            pass
        return True


class IslemDeposu:
    def __init__(self, koleksiyon):
        self.koleksiyon = koleksiyon

    def son_islemler(self, adet):
        kayitlar = list(self.koleksiyon.find({}).sort("_id", -1).limit(adet))
        return [k["bilgiler"] for k in reversed(kayitlar)]

    def ekle(self, bilgiler):
        self.koleksiyon.insert_one({"bilgiler": bilgiler})

    def plaka_degistir(self, eski, yeni, giris_saati):
        self.koleksiyon.update_many({"bilgiler.0": eski, "bilgiler.2": giris_saati},
                                    {"$set": {"bilgiler.0": yeni}})


class AyarDeposu:
    def __init__(self, koleksiyon):
        self.koleksiyon = koleksiyon

    def getir(self):
        ayarlar = self.koleksiyon.find_one({"_id": "genel"}) or {}
        ayarlar.pop("_id", None)
        return ayarlar

    def kaydet(self, ayarlar):
        self.koleksiyon.replace_one({"_id": "genel"}, {"_id": "genel", **ayarlar}, upsert=True)


arac_deposu = AracDeposu(mongodb.araclar)
gecmis_deposu = GecmisDeposu(mongodb.gecmis)
park_yeri_deposu = ParkYeriDeposu(mongodb.park_yerleri)
abone_deposu = AboneDeposu(mongodb.aboneler)
odeme_deposu = OdemeDeposu(mongodb.abonelik_odemeleri)
islem_deposu = IslemDeposu(mongodb.islemler)
ayar_deposu = AyarDeposu(mongodb.ayarlar)
