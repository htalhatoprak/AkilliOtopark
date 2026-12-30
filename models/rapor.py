from datetime import datetime, time


class Rapor:
    def __init__(self, gecmis, icerideki_araclar, odemeler, baslangic, bitis, park_yeri_sayisi, simdi=None):
        self.baslangic = baslangic
        self.bitis = bitis
        self.kayitlar = [k for k in gecmis if baslangic <= k.cikis_saati.date() <= bitis]
        self.odemeler = [o for o in odemeler if baslangic <= o.tarih <= bitis]
        self._park_yeri_sayisi = park_yeri_sayisi
        simdi = simdi or datetime.now()
        self._parklar = ([(k.giris_saati, k.cikis_saati) for k in gecmis]
                         + [(a.giris_saati, simdi) for a in icerideki_araclar])
        self._ilk_an = datetime.combine(baslangic, time.min)
        self._son_an = min(datetime.combine(bitis, time.max), simdi)

    @property
    def arac_sayisi(self):
        return len(self.kayitlar)

    @property
    def park_geliri(self):
        return sum(k.ucret for k in self.kayitlar)

    @property
    def abonelik_geliri(self):
        return sum(o.tutar for o in self.odemeler)

    @property
    def toplam_gelir(self):
        return self.park_geliri + self.abonelik_geliri

    @property
    def ortalama_sure_saat(self):
        if not self.kayitlar:
            return 0
        return sum(k.sure_saniye for k in self.kayitlar) / len(self.kayitlar) / 3600

    @property
    def doluluk_orani(self):
        toplam = (self._son_an - self._ilk_an).total_seconds() * self._park_yeri_sayisi
        if toplam <= 0:
            return 0
        dolu = sum(max((min(cikis, self._son_an) - max(giris, self._ilk_an)).total_seconds(), 0)
                   for giris, cikis in self._parklar)
        return dolu / toplam * 100

    def gunluk_gelirler(self):
        gelirler = {}
        for kayit in self.kayitlar:
            gun = kayit.cikis_saati.date()
            gelirler[gun] = gelirler.get(gun, 0) + kayit.ucret
        for odeme in self.odemeler:
            gelirler[odeme.tarih] = gelirler.get(odeme.tarih, 0) + odeme.tutar
        return dict(sorted(gelirler.items()))

    def tur_dagilimi(self):
        dagilim = {}
        for kayit in self.kayitlar:
            dagilim[kayit.arac_turu] = dagilim.get(kayit.arac_turu, 0) + 1
        return dagilim

    def saatlik_yogunluk(self):
        saatler = [0] * 24
        for giris, _ in self._parklar:
            if self.baslangic <= giris.date() <= self.bitis:
                saatler[giris.hour] += 1
        return saatler
