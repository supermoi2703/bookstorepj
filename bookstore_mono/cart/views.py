from django.shortcuts import redirect, render
from .models import Cart, CartItem
from books.models import Book
from accounts.models import Customer

print(">>> CART VIEWS LOADED <<<")

def add_to_cart(request, book_id):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    customer = Customer.objects.get(id=customer_id)
    cart, _ = Cart.objects.get_or_create(customer=customer)
    book = Book.objects.get(id=book_id)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book,
        defaults={'quantity': 1}   # ⭐ FIX LỖI Ở ĐÂY
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart_detail')


def cart_detail(request):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
    items = cart.items.select_related('book')

    return render(request, 'cart/cart_detail.html', {
        'cart': cart,
        'items': items
    })





