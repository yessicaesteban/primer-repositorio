from django.contrib import messages # se import messages
from urllib import request
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm # con eso indica que se utilizara esta autentificaion
from django.contrib.auth import login 
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    if request.method == 'POST':          # si el metodo que estamos ingresando es un post
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():               #si el formilario que estamos poniendo es valido 
            user = form.get_user()        # si es autenticado que se aga un login
            login(request, user)
            return redirect('inicio')
        else:                             #si este formulario no es valido 
            messages.error(request, "Usuario o contrasena incorrectos.")
    else:                                 # si el metodo no es post
        form =AuthenticationForm()        # metodo para autentificar como un usuario
    return render(request,'base.html', {'form': form})# se creo en templates base.html


def salir(request):
    logout(request)
    return redirect('home')   # esta parte es para que cuando se precione cerrar session se baya a inicio de session

#  esta parte es un atajo de seguridad
@login_required(login_url='/')   # si no esta logueado que mande a la vista inicio

def  inicio(request):
    user = request.user             #
    return render(request, 'inicio.html', {'usuario':user})  # me creo en templates incio 

def registroUser(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            user = form.instance
            login(request, user) # con esto el usuario que se ba a registrar se ba a loguear
            return redirect('inicio')
    else:
        form = UserCreationForm()
 # este {'form': form} es un diccionario 
    return render(request, 'registroUser.html',{'form':form})  #ahora se crea el archivo en templates  registroUser.html