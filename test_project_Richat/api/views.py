import stripe

from django.shortcuts import redirect
from django.urls import reverse

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from items.models import Items
from orders.models import Orders
from discount_and_tax.models import Discounts, Tax
# Create your views here.

class CreateStripePaymentIntentForItem(APIView):

    def get(self, request, item_name):
        item = Items.objects.get(name = item_name)

        intent = stripe.PaymentIntent.create(
            amount=item.price * 100,
            currency="usd",
            automatic_payment_methods={"enabled": True},
        )
        return Response(data = {"ClientSecret":intent["client_secret"]}, status = status.HTTP_200_OK)
    

class CreateStripePaymentIntenForOrder(APIView):

    def get(self, request, order_id):
        order = Orders.objects.get(pk = order_id)
        amount_details = {}
        try:
            dis = Discounts.objects.get(order = order)
            amount_details["discount_amount"] = dis.percent
        except Discounts.DoesNotExist:
            dis = Discounts(percent = 1)
        try:
            tax = Tax.objects.get(order = order)
            amount_details["tax"] = {"total_tax_amount": int(order.price * (tax.percent / 100))}
        except Tax.DoesNotExist:
            tax = Tax(percent = 0)
        intent = stripe.PaymentIntent.create(
            amount = order.price * 100,
            currency = "usd",
            automatic_payment_methods={"enabled": True},
            amount_details = amount_details
        )
        return Response(data = {"ClientSecret":intent["client_secret"]})
    

class CreateStripeSessionItem(APIView):

    def get(self, request, item_name):
        item = Items.objects.get(name = item_name)
        checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[
                    {
                        'price_data': {
                            'currency': 'usd', 
                            'unit_amount': item.price * 100, 
                            'product_data': {
                                'name': item.name,
                            },
                        },
                        'quantity': 1,
                    }
                ],
                mode='payment',
                success_url='http://127.0.0.1:8000/',
                cancel_url='http://127.0.0.1:8000/',
            )
        return Response({'sessionId':checkout_session.id}, status = status.HTTP_200_OK)


class CreateStripeSessionOrder(APIView):

    def get(self, request, order_id):
        order = Orders.objects.get(pk = order_id)
        try:
            dis = Discounts.objects.get(order = order)
        except Discounts.DoesNotExist:
            dis = Discounts(percent = 0)
        try:
            tax = Tax.objects.get(order = order)
        except Tax.DoesNotExist:
            tax = Tax(percent = 0)

        final_price = order.price + (order.price * (tax.percent / 100)) - (order.price * (dis.percent / 100))

        checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[
                    {
                        'price_data': {
                            'currency': 'usd',
                            'unit_amount': int(final_price) * 100, 
                            'product_data': {
                                'name': f"Order id {order.id}",
                            },
                        },
                        'quantity': 1,
                    }
                ],
                mode='payment',
                success_url='http://127.0.0.1:8000/',
                cancel_url='http://127.0.0.1:8000/',
            )
        return Response(data = {"sessionId": checkout_session.id}, status = status.HTTP_200_OK)