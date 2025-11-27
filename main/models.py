from django.db import models
from django.contrib.auth.models import User

# 1. Üyelik Planları
class UyelikPlani(models.Model):
    ad = models.CharField(max_length=50, verbose_name="Plan Adı")
    fiyat = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ücret")
    sure_gun = models.IntegerField(verbose_name="Süre (Gün)")
    aciklama = models.TextField(blank=True, null=True, verbose_name="Plan Detayları")

    def __str__(self):
        return self.ad

# 2. Antrenörler
class Antrenor(models.Model):
    ad_soyad = models.CharField(max_length=100, verbose_name="Ad Soyad")
    uzmanlik = models.CharField(max_length=100, verbose_name="Uzmanlık Alanı")
    telefon = models.CharField(max_length=15, verbose_name="Telefon")
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.ad_soyad

# 3. Üyeler (Müşteriler)
class Uye(models.Model):
    # Teknik Bağlantı (Login için)
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Kullanıcı Hesabı")
    
    # GÖRSEL İÇİN (Tabloda adını görmek istiyoruz)
    ad_soyad = models.CharField(max_length=100, verbose_name="Ad Soyad")
    
    telefon = models.CharField(max_length=15, verbose_name="Telefon")
    dogum_tarihi = models.DateField(blank=True, null=True, verbose_name="Doğum Tarihi")
    
    # İlişkiler
    uyelik_plani = models.ForeignKey(UyelikPlani, on_delete=models.SET_NULL, null=True, verbose_name="Üyelik Planı")
    antrenor = models.ForeignKey(Antrenor, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Özel Antrenör")
    
    kayit_tarihi = models.DateTimeField(auto_now_add=True, verbose_name="Kayıt Tarihi")
    aktif_mi = models.BooleanField(default=True, verbose_name="Üyelik Aktif mi?")

    def __str__(self):
        return self.ad_soyad  # Artık ismi döndürecek

# 4. Ödeme Geçmişi
class Odeme(models.Model):
    uye = models.ForeignKey(Uye, on_delete=models.CASCADE, verbose_name="Üye")
    tutar = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ödenen Tutar")
    odeme_tarihi = models.DateTimeField(auto_now_add=True, verbose_name="Ödeme Tarihi")
    
    kart_sahibi = models.CharField(max_length=100, verbose_name="Kart Sahibi", blank=True, null=True)
    kart_son_4_hane = models.CharField(max_length=4, verbose_name="Kartın Son 4 Hanesi", blank=True, null=True)
    aciklama = models.CharField(max_length=200, blank=True, null=True, verbose_name="Not")

    def __str__(self):
        return f"{self.uye} - {self.tutar} TL"