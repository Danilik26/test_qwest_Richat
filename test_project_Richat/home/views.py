from django.shortcuts import render, redirect
from django.contrib.auth.models import AnonymousUser

from items.models import Items
from orders.models import Orders
from discount_and_tax.models import Discounts, Tax

# Create your views here.

def home(request):
    context = {

    }
    return render(request, "home/homapage.html", context)

def set_start_data(request):
    i1 = Items.objects.create(name = "apple", description = "more description", price = 30.0)
    i2 = Items.objects.create(name = "banana", description = "more description", price = 40.0)
    i3 = Items.objects.create(name = "orange", description = "more description", price = 50.0)
    i4 = Items.objects.create(name = "pinaple", description = "more description", price = 60.0)
    i5 = Items.objects.create(name = "strobery", description = "more description", price = 70.0)

    if request.user != AnonymousUser():
        order1 = Orders.objects.create(user = request.user)
    else:
        order1 = Orders.objects.create()
    order1.items.add(i1)
    order1.items.add(i2)
    order1.save()
    
    if request.user != AnonymousUser():
        order2 = Orders.objects.create(user = request.user)
    else:
        order2 = Orders.objects.create()
    order2.items.add(i3)
    order2.items.add(i4)
    order2.items.add(i5)
    order2.save()

    if request.user != AnonymousUser():
        order3 = Orders.objects.create(user = request.user)
    else:
        order3 = Orders.objects.create()
    order3.items.add(i1)
    order3.items.add(i3)
    order3.items.add(i5)
    order3.save()

    dis1 = Discounts.objects.create(order = order1, percent = 0.03)
    dis2 = Discounts.objects.create(order = order2, percent = 0.5)

    tax1 = Tax.objects.create(order = order1, percent = 0.22)
    tax2 = Tax.objects.create(order = order2, percent = 0.22)
    tax3 = Tax.objects.create(order = order3, percent = 0.22)
    return redirect("home")