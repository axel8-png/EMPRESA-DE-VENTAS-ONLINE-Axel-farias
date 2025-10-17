from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def home(request):
    productos = Producto.objects.all()
    context = {'productos': productos}
    return render(request, 'core/home.html', context)

def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    context = {
        'categoria_seleccionada': categoria,
        'productos': productos
    }
    return render(request, 'core/categoria.html', context)

def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    context = {'producto': producto}
    return render(request, 'core/detalle_producto.html', context)