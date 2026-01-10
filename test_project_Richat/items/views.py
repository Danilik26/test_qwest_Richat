from django.shortcuts import render
from django.conf import settings
from django.views import View
from django.http import JsonResponse

from items.models import Items
from orders.models import Orders
# Create your views here.

class AppItemToOrder(View):

    def post(self, request, item_name, order_id):
        order = Orders.objects.get(pk = order_id)
        item = Items.objects.get(name = item_name)
        order.items.add(item)
        order.save()
        return JsonResponse(data = {})


def view_all_items(request):
    all_items = Items.objects.all()
    context = {
        "all_items": all_items
    }
    return render(request, "items/show_all_items.html", context)

def view_one_item(request, name_item):
    item = Items.objects.get(name = name_item)
    context = {
        "item":item,
        "Stripe_Publish_key": settings.STRIPE_PUBLISHABLE_KEY
    }
    return render(request, "items/show_one_item.html", context)

