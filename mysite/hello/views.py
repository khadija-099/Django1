from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def index(request):
#     return HttpResponse("Hi Khadija!")

def index(request):
    return render(request, "hello/index.html")

def brian(request):
    return HttpResponse("Heyyy Brian!!")

def david(request):
    return HttpResponse('Whats up David?')


# def greet(request, name):
#     return HttpResponse(f"Heyyy {name.capitalize()}")

def greet(request, name):
    return render(request, "hello/greetings.html", {
        "name": name.capitalize()
    })