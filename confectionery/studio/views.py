from django.shortcuts import render
from .models import CakeCard

def index(request):
    cards = CakeCard.objects.all()
    return render(request, 'index.html', {'cards': cards})