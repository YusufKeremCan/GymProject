from django.contrib import admin
from .models import *

# Tüm tabloları panele ekle
admin.site.register(UyelikPlani)
admin.site.register(Antrenor)
admin.site.register(Uye)
admin.site.register(VucutOlcusu)      # <-- Yeni geldi
admin.site.register(AntrenmanProgrami)# <-- Yeni geldi
admin.site.register(PaketTalebi)      # <-- Yeni geldi
admin.site.register(Odeme)