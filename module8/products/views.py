# products/views.py
from django.shortcuts import render
from django.http import HttpResponse 

def home(request):
    return HttpResponse('<h1>Welcome to ToriloShop!</p>') 


def product_list(request):
    return HttpResponse('<h1>Our Products</h1><p>Coming soon...</p>')


def about(request):
    return HttpResponse('<h1>About Us</h1><p>We sell great products.</p>')
# Create your views here.
