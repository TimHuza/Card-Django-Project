from django.shortcuts import render, get_object_or_404
from .models import CardOne


def card_list(request):
    cards = CardOne.objects.all()
    return render(request, 'projects/card_list.html', {'cards': cards})


def card_detail(request, slug):
    card = get_object_or_404(CardOne, slug=slug)
    return render(request, 'projects/card_detail.html', {'card': card})