from django.urls import path
from . import views
urlpatterns = [path("", views.home, name="home"), path("cars/", views.cars, name="cars"), path("terms/", views.terms, name="terms"), path("contact/", views.contact, name="contact")]
