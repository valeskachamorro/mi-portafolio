from django.shortcuts import render, redirect
from .form import ContactoForm
from django.contrib.auth.decorators import login_required
from .models import Servicio, Cliente   
# Create your views here.
def inicio(request):
    return render(request,'inicio.html')

def Contactanos(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            consulta = form.cleaned_data['consulta']
            # Guardar los datos en la base de datos
            Cliente.objects.create(
                nombre=nombre,
                correo_electronico=email,
                consulta=consulta
            )
            return redirect('resultado_contacto')
    else:
        form = ContactoForm()
    return render(request,'contacto.html',{'form':form})

def resultado_contacto(request):
    return render(request,'resultado_contacto.html')

def somos(request):
    return render(request,'somos.html')

def contabilidad(request):
    return render(request,'contabilidad.html')

def condominios(request):
    return render(request,'condominios.html')

def asesorias(request):
    return render(request,'asesoria.html')

def acceso(request):
    return render(request,'acceso.html')
    
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


