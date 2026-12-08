from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_user, name="login"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('add-expense/', views.add_expense, name="add_expense"),
    path('expenses/', views.expenses_list, name="expenses_list"),
    path('logout/', views.logout_user, name="logout"),
]
