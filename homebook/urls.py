from django.urls import path, re_path
from django.contrib.auth.views import LogoutView

from . import views


urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login_view, name="login"),
    path('logout/', LogoutView.as_view(next_page="index"), name="logout"),
    path('register/', views.register_view, name="register"),
    path('onboarding/', views.onboarding_view, name="onboarding"),
    re_path(r"^app/.*$", views.spa_view, name="spa"),
]
