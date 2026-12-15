from django.http import HttpRequest
from django.shortcuts import render, redirect

from homebook.forms import LoginForm, RegisterForm

def index(request: HttpRequest):

   return redirect(login)

def login(request: HttpRequest):
   form = LoginForm()

   return render(request, 'login.html', {
      "form": form
   })

def register(request: HttpRequest):
   form = RegisterForm()

   return render(request, 'register.html', {
      "form": form
   })
