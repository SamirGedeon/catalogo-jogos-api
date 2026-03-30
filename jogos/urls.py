from django.urls import path
from . import views

urlpatterns = [
    path('jogos/', views.listar_jogos),
    path('jogos/jogando/', views.jogos_jogando),
]