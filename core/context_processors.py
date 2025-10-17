from .models import Categoria

def get_categories(request):
    """Devuelve todas las categorías para ser usadas en el navbar."""
    return {'categorias': Categoria.objects.all()}