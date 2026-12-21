from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import LoginForm, RegisterForm, CreateHouseholdForm, JoinHouseholdForm
from .models import Household, Membership, Period


def index(request: HttpRequest) -> HttpResponse:

   if not request.user.is_authenticated:
      return redirect('login')

   if not hasattr(request.user, 'membership'):
      return redirect('onboarding')

   return redirect('/app/list/')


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

   create_household_form = CreateHouseholdForm()
   join_household_form = JoinHouseholdForm()

   if request.method == "POST":
      if "create-household-submit" in request.POST:
         create_household_form = CreateHouseholdForm(request.POST)

         if create_household_form.is_valid():
            new_household = create_household_form.save()
            Period.objects.create(household=new_household)
            Membership.objects.create(user = request.user, household = new_household, role = Membership.Role.OWNER)

            return redirect('index')

      elif "join-household-submit" in request.POST:
         join_household_form = JoinHouseholdForm(request.POST)

         if join_household_form.is_valid():
            code = join_household_form.cleaned_data["invite_code"]
            household = Household.objects.get(invite_code=code)
            Membership.objects.create(user = request.user, household = household, role = Membership.Role.MEMBER)

            return redirect('index')


   return render(request, 'onboarding.html', {
      "create_household_form": create_household_form,
      "join_household_form": join_household_form,
   })


def spa_view(request: HttpRequest) -> HttpResponse:
   return render(request, 'app.html')