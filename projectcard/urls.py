from django.urls import path
from . import views

app_name = 'projectcard'

urlpatterns = [
    path('', views.card_list, name='card_list'),
    path('<slug:slug>/', views.card_detail, name='card_detail'),
]