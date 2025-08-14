from django.http import HttpResponse
from django.shortcuts import render

def home(request):
  #return HttpResponse("Welcome, you are learning Django")
  return render(request, 'website/index.html')

def about(request):
  #return HttpResponse("Welcome, you are learning Django")
  return render(request, 'website/index2.html')

def contact(request):
  #return HttpResponse("Welcome, you are learning Django")
  return render(request, 'website/index3.html')