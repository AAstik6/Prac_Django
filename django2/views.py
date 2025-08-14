from django.shortcuts import render
from .models import ChaiVariety, Store
from .forms import ChaiVarietyForm
# Create your views here.

def all_beverages(request):
  chais = ChaiVariety.objects.all()
  return render(request, 'django2/all_django2.html', {'chais': chais})

def chai_store_view(request):
  stores = None
  if request.method == 'POST':
    form = ChaiVarietyForm(request.POST)
    if form.is_valid():
      chai_variety = form.cleaned_data['chai_variety']
      stores = Store.objects.filter(chai_varieties = chai_variety)
  else:
    form = ChaiVarietyForm()
  return render(request, 'django2/chai_stores.html', {'stores': stores, 'form': form})

