from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import render, get_object_or_404, redirect

from .models import Category, Product, Order
from .cart import Cart
from .forms import CheckoutForm


def home(request):
    categories = Category.objects.all()
    new_products = Product.objects.filter(is_available=True).order_by('-created_at')[:8]
    return render(request, 'shop/home.html', {
        'categories': categories,
        'new_products': new_products,
    })


def catalog(request):
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    current_category = None

    cat_slug = request.GET.get('category')
    if cat_slug:
        current_category = get_object_or_404(Category, slug=cat_slug)
        products = products.filter(category=current_category)

    q = request.GET.get('q', '').strip()
    if q:
        products = products.filter(name__icontains=q)

    for key, lookup in (('min_price', 'price__gte'), ('max_price', 'price__lte')):
        value = request.GET.get(key)
        if value:
            try:
                products = products.filter(**{lookup: Decimal(value)})
            except (InvalidOperation, ValueError):
                pass

    sort = request.GET.get('sort', 'new')
    if sort == 'cheap':
        products = products.order_by('price')
    elif sort == 'expensive':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created_at')

    paginator = Paginator(products, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'shop/catalog.html', {
        'page_obj': page_obj,
        'categories': categories,
        'current_category': current_category,
        'q': q,
        'sort': sort,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'shop/product.html', {'product': product})


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'shop/cart.html', {'cart': cart})


def cart_add(request):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=request.POST.get('product_id'))
        cart = Cart(request)
        quantity = int(request.POST.get('quantity', 1))
        cart.add(product, quantity=quantity, update_quantity=False)
        messages.success(request, f'«{product.name}» добавлен в корзину.')
    return redirect(request.POST.get('next', 'shop:cart'))


def cart_remove(request):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=request.POST.get('product_id'))
        cart = Cart(request)
        cart.remove(product)
        messages.info(request, f'«{product.name}» удалён из корзины.')
    return redirect('shop:cart')


def cart_update(request):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=request.POST.get('product_id'))
        cart = Cart(request)
        quantity = max(0, int(request.POST.get('quantity', 1)))
        if quantity == 0:
            cart.remove(product)
        else:
            cart.add(product, quantity=quantity, update_quantity=True)
    return redirect('shop:cart')


@login_required
def checkout(request):
    cart = Cart(request)
    if not cart.cart:
        messages.warning(request, 'Корзина пуста — сначала добавьте товары.')
        return redirect('shop:catalog')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    order = Order.objects.create(
                        buyer=request.user,
                        total_price=cart.get_total_price(),
                        **form.cleaned_data,
                    )
                    for item in cart:
                        product = item['product']
                        if product.stock < item['quantity']:
                            raise ValueError(
                                f'Недостаточно на складе: «{product.name}» '
                                f'(в наличии {product.stock} шт.)'
                            )
                        order.items.create(
                            product=product,
                            price=item['price'],
                            quantity=item['quantity'],
                        )
                        product.stock -= item['quantity']
                        product.save()
                cart.clear()
                messages.success(request, f'Заказ №{order.pk} создан. Перейдите к оплате.')
                return redirect('shop:pay', order_id=order.pk)
            except ValueError as e:
                messages.error(request, str(e))
    else:
        form = CheckoutForm(initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        })

    return render(request, 'shop/checkout.html', {'form': form, 'cart': cart})


@login_required
def pay(request, order_id):
    order = get_object_or_404(Order, id=order_id, buyer=request.user)
    if order.status != Order.STATUS_NEW:
        messages.info(request, 'Этот заказ уже оплачен или закрыт.')
        return redirect('shop:order_detail', order_id=order.pk)
    if request.method == 'POST':
        order.status = Order.STATUS_PAID
        order.save()
        messages.success(request, f'Оплата заказа №{order.pk} прошла успешно!')
        return redirect('shop:order_detail', order_id=order.pk)
    return render(request, 'shop/pay.html', {'order': order})


@login_required
def orders(request):
    my_orders = Order.objects.filter(buyer=request.user)
    return render(request, 'shop/orders.html', {'orders': my_orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, buyer=request.user)
    return render(request, 'shop/order_detail.html', {'order': order})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('shop:catalog')
    else:
        form = UserCreationForm()
    return render(request, 'shop/register.html', {'form': form})