from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, world! Main app is working.")

def index(request):
    return render(request, 'main/index.html')

def attractions(request):
    return render(request, 'main/attractions.html')

def recommendation(request):
    return render(request, 'main/recommendation.html')

def about(request):
    return render(request, 'main/about.html')
