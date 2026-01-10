from django.urls import path

from . import views

urlpatterns = [
    path("add_item/<str:item_name>/<int:order_id>", views.AppItemToOrder.as_view(), name = "add_item"),
    path("all_items/", views.view_all_items, name = "all_items"),
    path("<str:name_item>/", views.view_one_item, name = "one_item"),
]