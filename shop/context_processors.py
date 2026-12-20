from .cart import Cart
from .models import Category


def cart(request):
    return {
        'cart': Cart(request),
        'categories_nav': Category.objects.all()[:6],
    }