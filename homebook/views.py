from django.http import HttpRequest
from django.shortcuts import render, redirect

def index(request: HttpRequest):

   return redirect(login)

def login(request: HttpRequest):

   return render(request, 'login.html')

def register(request: HttpRequest):

   return render(request, 'register.html')
