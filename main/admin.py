from django.contrib import admin
from .models import UyelikPlani, Antrenor, Uye, Odeme

# Tabloları Admin Panelinde Göster
admin.site.register(UyelikPlani)
admin.site.register(Antrenor)
admin.site.register(Uye)
admin.site.register(Odeme)