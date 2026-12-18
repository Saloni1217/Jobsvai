from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

from django.http import JsonResponse

def health(request):
    return JsonResponse({
        "status": "ok"
    })