from django.shortcuts import render
from tienda.models import Categoria, Producto

# Create your views here.
def main(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()  
    context = {'productos': productos, 'categorias': categorias}
    return render(request, 'base.html', context)

#aqui creo la vista lista_productos para mostrar todos los productos
def lista_productos(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    context = {'productos': productos, 'categorias': categorias}
    return render(request, 'tienda.html', context)

#aqui creo la vista detalle_producto para mostrar los detalles de un producto
def detalle_producto(request, id):
    
    producto = Producto.objects.get(id=id)
    context = {'producto': producto}
    return render(request, 'detalle.html', context)



#aqui uso try catch para manejar el error si la categoria no existe
def producto_por_categoria(request, categoria_id):
    categorias = Categoria.objects.all()  
    try:
        categoria = Categoria.objects.get(id=categoria_id)
        productos = Producto.objects.filter(categoria=categoria)
    except Categoria.DoesNotExist:
        categoria = None
        productos = Producto.objects.none()
    context = {
        'productos': productos,
        'categorias': categorias,
        'categoria_actual': categoria,
    }
    return render(request, 'categoria.html', context)