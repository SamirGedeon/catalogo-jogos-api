from django.http import JsonResponse
from .models import Jogo

def listar_jogos(request):
    jogos = Jogo.objects.all().values()
    return JsonResponse(list(jogos), safe=False)

def jogos_jogando(request):
    jogos = Jogo.objects.filter(status='jogando').values()
    return JsonResponse(list(jogos), safe=False)
