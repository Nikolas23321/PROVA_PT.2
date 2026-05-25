from django.urls import path

from .views import lista, detalhe

app_name = 'musicas'

urlpatterns = [
    path('lista/', lista, name='lista'),
    path('detalhes/', detalhe, name='detalhe'),
]
