from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse('<h1>captain of rcb is rajat patidar</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>captain of mi is kohli</h1>')

