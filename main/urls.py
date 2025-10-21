from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('', views.index, name='index'),
    path('attractions/', views.attractions, name='attractions'),
    path('recommendation/', views.recommendation, name='recommendation'),
    path('about/', views.about, name='about'),
]
