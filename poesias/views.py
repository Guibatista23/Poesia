from django.shortcuts import render
from .models import Poesia

def lista_poesias(request):
    poesias = Poesia.objects.all().order_by('titulo')
    return render(request, 'poesias/lista_poesias.html', {'poesias': poesias})