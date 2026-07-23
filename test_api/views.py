from django.shortcuts import render
from rest_framework import generics
from .serializers import TestModelSerializer
from .models import TestModel


def home(request):
    return render(request, "home.html")
class TestModelView(generics.ListCreateAPIView):
    queryset = TestModel.objects.all()
    serializer_class = TestModelSerializer


class TestModelUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TestModel.objects.all()
    serializer_class = TestModelSerializer


