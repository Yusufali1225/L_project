from django.shortcuts import render
from rest_framework import generics

from about.models import About
from about.serializer import AboutSerializer


class AboutList(generics.ListAPIView):
    queryset = About.objects.all()
    serializer_class = AboutSerializer

class AboutCreate(generics.CreateAPIView):
    queryset = About.objects.all
    serializer_class = AboutSerializer

class AboutUpdate(generics.UpdateAPIView):
    queryset = About.objects.all
    serializer_class = AboutSerializer

class AboutDestroy(generics.DestroyAPIView):
    queryset = About.objects.all
    serializer_class = AboutSerializer
