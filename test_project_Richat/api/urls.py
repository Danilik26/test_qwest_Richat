from django.urls import path

from . import views

urlpatterns = [
    path("paymentintent/create_stripe_paymentelement_item/<str:item_name>/", views.CreateStripePaymentIntentForItem.as_view(), name = "create_stripe_paymentelement_item"),
    path("paymentintent/create_stripe_paymentelement_order/<int:order_id>/", views.CreateStripePaymentIntenForOrder.as_view(), name = "create_stripe_paymentelement_order"),
    path("session/create_stripe_checout_session_item/<str:item_name>/", views.CreateStripeSessionItem.as_view(), name = "create_stripe_checout_session_item"),
    path("session/create_stripe_checout_session_ordes/<int:order_id>", views.CreateStripeSessionOrder.as_view(), name = "create_stripe_checout_session_ordes")
]