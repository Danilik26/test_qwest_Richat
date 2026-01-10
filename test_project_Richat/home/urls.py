from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name = "home"),
    path("set_test_data/", views.set_start_data, name = "set_start_data")
]