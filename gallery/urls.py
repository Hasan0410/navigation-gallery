from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload, name='upload'),
    path('artist/', views.artist, name='artist'),
    path('exhibitions/', views.exhibitions, name='exhibitions'),
    path('contact/', views.contact, name='contact'),
]
