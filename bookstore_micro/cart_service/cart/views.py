import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Cart, CartItem

CUSTOMER_SERVICE = "http://127.0.0.1:8001/api/customers/"
BOOK_SERVICE = "http://127.0.0.1:8002/api/books/"

@api_view(['POST'])
def add_to_cart(request):
    customer_id = request.data.get('customer_id')
    book_id = request.data.get('book_id')
    quantity = request.data.get('quantity')

    # kiểm tra customer tồn tại
    customer_check = requests.get(CUSTOMER_SERVICE)
    
    cart, created = Cart.objects.get_or_create(customer_id=customer_id)

    CartItem.objects.create(
        cart=cart,
        book_id=book_id,
        quantity=quantity
    )

    return Response({"message": "Added to cart"})

@api_view(['GET'])
def view_cart(request, customer_id):
    try:
        cart = Cart.objects.get(customer_id=customer_id)
        items = CartItem.objects.filter(cart=cart)

        data = []
        for item in items:
            data.append({
                "book_id": item.book_id,
                "quantity": item.quantity
            })

        return Response({
            "cart_id": cart.id,
            "customer_id": customer_id,
            "items": data
        })
    except:
        return Response({"message": "Cart empty"})
