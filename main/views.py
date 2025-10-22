from django.shortcuts import render, redirect
from .models import Attraction, Business, Preference

def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def home(request):
    # Combine attractions and businesses
    attractions = Attraction.objects.all()
    businesses = Business.objects.all()
    places = list(attractions) + list(businesses)  # unified list
    return render(request, 'main/home.html', {'places': places})

def preferences(request):
    preferences = Preference.objects.all()
    return render(request, 'main/preferences.html', {'preferences': preferences})

def save_preferences(request):
    if request.method == 'POST':
        selected = request.POST.getlist('preferences')
        attractions = Attraction.objects.filter(category__name__in=selected)
        businesses = Business.objects.filter(category__name__in=selected)
        recommended_places = list(attractions) + list(businesses)
        return render(request, 'main/recommendation.html', {
            'places': recommended_places,
            'selected_preferences': selected
        })
    return redirect('preferences')
