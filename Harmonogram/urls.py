from django.urls import path
from . import views

# Widok strony głównej
def home_view(request):
    return HttpResponse("<h1>LEŚNA KULA</h1>")


urlpatterns = [
    path('macierz/', views.rezerwacje_dzien, name='macierz'),
    #path('dodaj/', views.dodaj_rezerwacje, name='dodaj_rezerwacje'),
    path('', views.home_view, name='home'),  # <--- nowa ścieżka dla strony głównej
    path('logowanie/', views.logowanie_view, name='logowanie'),
    path('kontakt/', views.kontakt_view, name='kontakt'),
]