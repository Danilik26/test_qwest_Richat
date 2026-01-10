from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.http import JsonResponse
from django.conf import settings


from orders.models import Orders

# Create your views here.

@method_decorator(login_required, name='dispatch')
class CreateOrder(View):

    def post(self, request):
        order = Orders.objects.create(user = request.user)
        return JsonResponse(data = {"created":order.id})
    
@login_required
def show_info_order(request):
    orders = Orders.objects.filter(user = request.user)
    context = {
        "orders": orders,
        "STRIPE_PUBLISHABLE_KEY":settings.STRIPE_PUBLISHABLE_KEY
    }
    return render(request, "orders/show_info_order.html", context)