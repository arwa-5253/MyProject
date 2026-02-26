# store/views.py
import stripe
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order

stripe.api_key = settings.STRIPE_SECRET_KEY

def home(request):
    products = Product.objects.all()
    orders = Order.objects.filter(paid=True)
    return render(request, 'store/index.html', {'products': products, 'orders': orders})

def checkout(request, pk):
    product = get_object_or_404(Product, id=pk)
    quantity_str = request.POST.get("quantity", "1")  # default 1
    try:
        quantity = int(quantity_str)
    except ValueError:
        quantity = 1
    if quantity <= 0:
        quantity = 1

    # Stripe checkout session
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'inr',
                'product_data': {'name': product.name},
                'unit_amount': int(product.price * 100),
            },
            'quantity': quantity,
        }],
        mode='payment',
        success_url=f'http://127.0.0.1:8000/success/?product_id={product.id}&quantity={quantity}',
        cancel_url='http://127.0.0.1:8000/cancel/',
    )
    return redirect(session.url)

def success(request):
    product_id = request.GET.get("product_id")
    quantity = request.GET.get("quantity")
    if product_id and quantity:
        product = get_object_or_404(Product, id=product_id)
        total = product.price * int(quantity)

        # DOUBLE ORDER PREVENTION
        if not Order.objects.filter(product=product, quantity=quantity, paid=True).exists():
            Order.objects.create(
                product=product,
                quantity=quantity,
                total_price=total,
                paid=True
            )

    return render(request, "store/success.html", {'message': 'Payment Successful!'})

def cancel(request):
    return render(request, "store/cancel.html")