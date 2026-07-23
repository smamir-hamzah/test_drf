from django.urls import path, include 
from .views import TestModelView, TestModelUpdateDeleteView,home

urlpatterns = [
    path('', home, name='home'),
    path('testmodel/', TestModelView.as_view(), name='testmodel-list-create'),
    path('testmodel/<int:pk>/', TestModelUpdateDeleteView.as_view(), name='testmodel-update-delete'),


]
