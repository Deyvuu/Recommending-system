from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('preferences/', views.preferences, name='preferences'),
    path('save-preferences/', views.save_preferences, name='save_preferences'),
    path('recommendation/', views.save_preferences, name='recommendation'),
    path('about/', views.about, name='about'),
]
