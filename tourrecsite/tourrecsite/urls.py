from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to TourRec!</h1><p>Your tourism recommendation system.</p>")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),  # default home page
]
