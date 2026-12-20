from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField('Название категории', max_length=100, unique=True)
    slug = models.SlugField('URL-код', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE,
        related_name='products', verbose_name='Категория',
    )
    name = models.CharField('Название товара', max_length=200)
    slug = models.SlugField('URL-код', max_length=200, unique=True)
    description = models.TextField('Описание', blank=True)
    price = models.DecimalField('Цена, руб.', max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField('Остаток на складе, шт.', default=0)
    image = models.URLField('Ссылка на изображение', blank=True)
    is_available = models.BooleanField('В продаже', default=True)
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
        indexes = [models.Index(fields=['category'])]

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_NEW = 'new'
    STATUS_PAID = 'paid'
    STATUS_SHIPPED = 'shipped'
    STATUS_DONE = 'done'
    STATUS_CANCELED = 'canceled'
    STATUS_CHOICES = [
        (STATUS_NEW, 'Новый'),
        (STATUS_PAID, 'Оплачен'),
        (STATUS_SHIPPED, 'Отправлен'),
        (STATUS_DONE, 'Выполнен'),
        (STATUS_CANCELED, 'Отменен'),
    ]

    buyer = models.ForeignKey(
        User, on_delete=models.SET_NULL,
        null=True, blank=True, verbose_name='Покупатель',
    )
    first_name = models.CharField('Имя получателя', max_length=100)
    last_name = models.CharField('Фамилия получателя', max_length=100)
    phone = models.CharField('Телефон', max_length=20)
    address = models.CharField('Адрес доставки', max_length=255)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    total_price = models.DecimalField('Итого, руб.', max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField('Дата заказа', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлён', auto_now=True)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'Заказ №{self.pk} — {self.first_name} {self.last_name}'


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE,
        related_name='items', verbose_name='Заказ',
    )
    product = models.ForeignKey(
        Product, on_delete=models.PROTECT,
        related_name='order_items', verbose_name='Товар',
    )
    price = models.DecimalField('Цена на момент покупки', max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField('Количество', default=1)

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'

    def get_line_total(self):
        return self.price * self.quantity

    def __str__(self):
        return f'{self.product.name} x{self.quantity}'