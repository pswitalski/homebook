from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import login

from homebook.forms import LoginForm, RegisterForm

def index(request: HttpRequest) -> HttpResponse:

   if request.user.is_authenticated:
      return HttpResponse(f'logged in as {request.user.username}')

   return redirect('login')

def login_view(request: HttpRequest) -> HttpResponse:
   if request.user.is_authenticated:
      return redirect('index')

   if request.method == "POST":
      form = LoginForm(request, data = request.POST)

      if form.is_valid():
         user = form.get_user()
         login(request, user)

         return redirect('index')

   else:
      form = LoginForm(request)

   return render(request, 'login.html', {
      "form": form
   })

def register_view(request: HttpRequest) -> HttpResponse:
   if request.user.is_authenticated:
      return redirect('index')

   if request.method == "POST":
      form = RegisterForm(request.POST)

      if form.is_valid():
         user = form.save()
         login(request, user)

         return redirect('index')

   else:
      form = RegisterForm()

   return render(request, 'register.html', {
      "form": form
   })
