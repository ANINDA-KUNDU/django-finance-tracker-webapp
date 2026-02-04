from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = "home"),
    path('create-income', views.create_income, name = "create_income"),
    path('create-audit', views.create_audit, name = "create_audit"),
    path('download-expense-csv', views.download_expense_csv, name = "download_expense_csv"),
]