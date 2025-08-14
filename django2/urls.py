
from django.urls import path
from . import views

# localhost:8000/django2/
# localhost:8000/django2/orders/


urlpatterns = [
    path("", views.all_beverages, name='all_beverages'),
    path("chai_store/", views.chai_store_view, name='chai_stores'),
]