from django.shortcuts import render
from deep_translator import GoogleTranslator
from forex_python.converter import CurrencyRates, CurrencyCodes
from django.http import JsonResponse


def home(request):
    return render(request,'converter/home.html')



# Create your views here.
