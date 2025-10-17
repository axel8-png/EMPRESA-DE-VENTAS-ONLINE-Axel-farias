# core/admin.py
from django.contrib import admin
from .models import Producto, Categoria

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'descripcion') 
    search_fields = ('nombre', 'descripcion')
    list_filter = ('stock', 'categoria')
    
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria)