from django.shortcuts import render
from rest_framework import generics
from blog.models import Blog
from blog.serializers import BlogSerializer


class BlogList(generics.ListAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class BlogCreate(generics.CreateAPIView):
    queryset = Blog.objects.all
    serializer_class = BlogSerializer

class BlogUpdate(generics.UpdateAPIView):
    queryset = Blog.objects.all
    serializer_class = BlogSerializer

class BlogDestroy(generics.DestroyAPIView):
    queryset = Blog.objects.all
    serializer_class = BlogSerializer

