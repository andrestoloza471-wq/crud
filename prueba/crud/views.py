from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Libro
from .forms import LibroForm
from django.db.models import Q

def lista_libros(request):
    libros = Libro.objects.all()
    query = request.GET.get('q')
    if query:
        libros = libros.filter(Q(titulo__icontains=query) | Q(autor__icontains=query))

    #Ordenacion (parametro ?order)
    orden = request.GET.get('order', 'titulo')
    direccion = request.GET.get('dir', 'asc')
    if orden in ['titulo', 'autor', 'fecha_publicacion']:
        if direccion == 'desc':
            libros = libros.order_by(f'-{orden}')
        else:
            libros = libros.order_by(orden)
    #Paginacion: 5 libros por pagina
    paginator = Paginator(libros, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'crud/lista.html', {
        'page_obj' : page_obj,
        'query' : query or '',
        'order' : orden,
        'dir' : direccion
    })

def detalle_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    return render(request, 'crud/detalle.html', {'libro': libro})

@login_required
def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro creado correctamente")
            return redirect('lista_libros')
    else: 
        form = LibroForm()
    return render(request, 'crud/form_libro.html', {'form' : form, 'titulo_ventana' : 'Nuevo Libro'})

@login_required
def editar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro actualizado correctamente")
            return redirect('detalle_libro', pk=libro.pk)
    else :
        form = LibroForm(instance=libro)
    return render(request, 'crud/form_libro.html', {'form' : form, 'titulo_ventana' : 'Editar Libro'})
     
@login_required
def eliminar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        libro.delete()
        messages.warning(request, "Libro eliminado correctamente")
        return redirect('lista_libros')
    return render(request, 'crud/eliminar_confirmar.html', {'libro': libro })

