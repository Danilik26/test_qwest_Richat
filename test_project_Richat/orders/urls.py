from django.urls import path

from . import views

urlpatterns = [
    path("create_new_order/", views.CreateOrder.as_view(), name = "creare_new_order"),
    path("show_info_order/", views.show_info_order, name = "show_info_order")
]