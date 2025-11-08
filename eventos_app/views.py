from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Evento
from .forms import EventoForm, RegistroForm

def index(request):
    eventos = Evento.objects.select_related('creado_por').order_by('-fecha')
    return render(request, 'eventos_app/index.html', {'eventos': eventos})

def detalle_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    return render(request, 'eventos_app/detalle_evento.html', {'evento': evento})

@login_required
def crear_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save(commit=False)
            evento.creado_por = request.user
            evento.save()
            return redirect('index')
    else:
        form = EventoForm()
    return render(request, 'eventos_app/crear_evento.html', {'form': form})

@login_required
def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.user != evento.creado_por:
        return redirect('index')
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = EventoForm(instance=evento)
    return render(request, 'eventos_app/editar_evento.html', {'form': form})

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = RegistroForm()
    return render(request, 'eventos_app/registro.html', {'form': form})
