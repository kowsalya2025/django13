# students/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_student, name='create_student'),
    path('cards/', views.view_cards, name='view_cards'),
]
