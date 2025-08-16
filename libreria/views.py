from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Libros
from .forms import LibrosForm


def inicio(request):
    return render(request, 'paginas/inicio.html')

def nosotros(request):
    return render(request, 'paginas/nosotros.html')

def libros(request):
    libros = Libros.objects.all()
    return render(request, 'libros/index.html', {'libros': libros})

def crear(request):
    form = LibrosForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('libros')
    return render(request, 'libros/crear.html', {'formulario': form})

def editar(request, id):
    libro = Libros.objects.get(id=id)
    formulario = LibrosForm(request.POST or None, request.FILES or None, instance=libro)
    if formulario.is_valid() and request.POST:
        formulario.save()
        return redirect('libros')
    return render(request, 'libros/editar.html', {'formulario': formulario,})

def eliminar(request, id):
    libro = Libros.objects.get(id=id)
    libro.delete()
    return redirect('libros')