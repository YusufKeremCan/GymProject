from django.db import models
from django.contrib.auth.models import User

# 1. PAKETLER (Silver, Gold, VIP)
class UyelikPlani(models.Model):
    ad = models.CharField(max_length=50, verbose_name="Paket Adı") 
    fiyat = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Aylık Fiyat")
    ozellikler = models.TextField(verbose_name="Özellikler", help_text="Maddeleri virgülle ayırın")
    
    def __str__(self):
        return self.ad

# 2. ANTRENÖRLER
class Antrenor(models.Model):
    ad_soyad = models.CharField(max_length=100, verbose_name="Ad Soyad")
    uzmanlik = models.CharField(max_length=100, verbose_name="Uzmanlık Alanı")
    biyografi = models.TextField(verbose_name="Biyografi", blank=True, null=True)
    basarilar = models.TextField(verbose_name="Başarılar", blank=True, null=True, help_text="Her satıra bir başarı yazın")
    email = models.EmailField(blank=True, null=True)
    telefon = models.CharField(max_length=15, verbose_name="Telefon", blank=True, null=True)

    def __str__(self):
        return self.ad_soyad

# 3. ÜYELER
class Uye(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Kullanıcı Hesabı")
    ad_soyad = models.CharField(max_length=100, verbose_name="Ad Soyad")
    telefon = models.CharField(max_length=15, verbose_name="Telefon")
    dogum_tarihi = models.DateField(blank=True, null=True, verbose_name="Doğum Tarihi")
    
    uyelik_plani = models.ForeignKey(UyelikPlani, on_delete=models.SET_NULL, null=True, verbose_name="Mevcut Paket")
    antrenor = models.ForeignKey(Antrenor, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Özel Antrenör")
    
    baslangic_tarihi = models.DateField(blank=True, null=True, verbose_name="Üyelik Başlangıç")
    bitis_tarihi = models.DateField(blank=True, null=True, verbose_name="Üyelik Bitiş")
    aktif_mi = models.BooleanField(default=True, verbose_name="Üyelik Aktif mi?")

    def __str__(self):
        return self.ad_soyad

# 4. VÜCUT ÖLÇÜLERİ
class VucutOlcusu(models.Model):
    uye = models.ForeignKey(Uye, on_delete=models.CASCADE, verbose_name="Üye")
    tarih = models.DateField(auto_now_add=True, verbose_name="Ölçüm Tarihi")
    
    boy = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Boy (cm)", blank=True, null=True)
    kilo = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Kilo (kg)", blank=True, null=True)
    gogus = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Göğüs (cm)", blank=True, null=True)
    bel = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Bel (cm)", blank=True, null=True)
    kol = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Kol (cm)", blank=True, null=True)
    bacak = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Bacak (cm)", blank=True, null=True)
    kalca = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Kalça (cm)", blank=True, null=True)
    on_kol = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Ön Kol (cm)", blank=True, null=True)
    
    def __str__(self):
        return f"{self.uye.ad_soyad} - {self.tarih}"

# 5. ANTRENMAN PROGRAMI
class AntrenmanProgrami(models.Model):
    uye = models.ForeignKey(Uye, on_delete=models.CASCADE, verbose_name="Üye")
    gun_adi = models.CharField(max_length=50, verbose_name="Gün Başlığı")
    
    hareket_1 = models.CharField(max_length=100, blank=True, verbose_name="1. Hareket")
    set_tekrar_1 = models.CharField(max_length=50, blank=True, verbose_name="Set x Tekrar")
    hareket_2 = models.CharField(max_length=100, blank=True, verbose_name="2. Hareket")
    set_tekrar_2 = models.CharField(max_length=50, blank=True, verbose_name="Set x Tekrar")
    hareket_3 = models.CharField(max_length=100, blank=True, verbose_name="3. Hareket")
    set_tekrar_3 = models.CharField(max_length=50, blank=True, verbose_name="Set x Tekrar")
    hareket_4 = models.CharField(max_length=100, blank=True, verbose_name="4. Hareket")
    set_tekrar_4 = models.CharField(max_length=50, blank=True, verbose_name="Set x Tekrar")

    def __str__(self):
        return f"{self.uye.ad_soyad} - {self.gun_adi}"

# 6. PAKET DEĞİŞİKLİK TALEBİ
class PaketTalebi(models.Model):
    DURUM_SECENEKLERI = [('BEKLIYOR', 'Bekliyor'), ('ONAYLANDI', 'Onaylandı'), ('REDDEDILDI', 'Reddedildi')]
    
    uye = models.ForeignKey(Uye, on_delete=models.CASCADE, verbose_name="Üye")
    mevcut_paket = models.CharField(max_length=50, verbose_name="Mevcut Paket")
    talep_edilen_paket = models.ForeignKey(UyelikPlani, on_delete=models.CASCADE, verbose_name="İstenen Paket")
    tarih = models.DateTimeField(auto_now_add=True)
    durum = models.CharField(max_length=20, choices=DURUM_SECENEKLERI, default='BEKLIYOR')

    def __str__(self):
        return f"{self.uye.ad_soyad} -> {self.talep_edilen_paket}"

# 7. ÖDEME GEÇMİŞİ
class Odeme(models.Model):
    DURUM_SECENEKLERI = [('BEKLIYOR', 'Bekliyor'), ('ODENDI', 'Ödendi'), ('IPTAL', 'İptal')]

    uye = models.ForeignKey(Uye, on_delete=models.CASCADE, verbose_name="Üye")
    tutar = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Tutar")
    aciklama = models.CharField(max_length=200, verbose_name="Açıklama") 
    tarih = models.DateField(auto_now_add=True, verbose_name="Tarih")
    odeme_yontemi = models.CharField(max_length=50, blank=True, null=True, verbose_name="Yöntem")
    durum = models.CharField(max_length=20, choices=DURUM_SECENEKLERI, default='BEKLIYOR', verbose_name="Durum")

    def __str__(self):
        return f"{self.uye.ad_soyad} - {self.tutar} TL"