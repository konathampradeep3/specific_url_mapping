from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse('<h1>captain of csk is ruturaj </h1>')
def vicecaptain(request):
    return HttpResponse('<h1>vice captain of csk is dhoni</h1>')

 
