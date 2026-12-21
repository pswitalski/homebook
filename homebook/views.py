from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from homebook.forms import LoginForm, RegisterForm


def index(request: HttpRequest) -> HttpResponse:

   if not request.user.is_authenticated:
      return redirect('login')

   if not hasattr(request.user, 'membership'):
      return redirect('onboarding')

   return HttpResponse('APP')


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


@login_required
def onboarding_view(request: HttpRequest) -> HttpResponse:
   if hasattr(request.user, 'membership'):
      return redirect('index')

   return render(request, 'onboarding.html')