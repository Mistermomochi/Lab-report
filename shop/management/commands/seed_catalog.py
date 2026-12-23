from decimal import Decimal
from django.core.management.base import BaseCommand
from shop.models import Category, Product


CATEGORIES = [
    ('Смартфоны', 'smartfony'),
    ('Ноутбуки', 'noutbuki'),
    ('Аудиотехника', 'audio'),
    ('Бытовая техника', 'bytovaya'),
]

PRODUCTS = [
    ('smartfony', 'Смартфон Galaxy A55 8/256 ГБ', 'galaxy-a55', '32990', 12,
     'AMOLED 6.6", тройная камера 50 Мп, батарея 5000 мА·ч, 5G.',
     'https://images.unsplash.com/photo-1610945415295-d9bbf067e5ed?w=600'),
    ('smartfony', 'Смартфон Redmi Note 13 Pro 8/256 ГБ', 'redmi-note-13-pro', '21490', 20,
     'Камера 200 Мп, экран 120 Гц, быстрая зарядка 67 Вт.',
     'https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600'),
    ('smartfony', 'Смартфон iPhone 15 128 ГБ', 'iphone-15-128', '74990', 5,
     'Чип A16 Bionic, динамический остров, USB-C, 48 Мп.',
     'https://images.unsplash.com/photo-1592286927505-1def25c715b8?w=600'),

    ('noutbuki', 'Ноутбук ASUS VivoBook 15 i5/16/512', 'asus-vivobook-15', '54990', 8,
     '15.6" Full HD, Intel Core i5, 16 ГБ ОЗУ, SSD 512 ГБ.',
     'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600'),
    ('noutbuki', 'Ноутбук Lenovo IdeaPad 3 Ryzen 5', 'lenovo-ideapad-3', '42990', 10,
     '15.6" FHD, Ryzen 5 5500U, 8 ГБ ОЗУ, SSD 256 ГБ.',
     'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600'),
    ('noutbuki', 'Ноутбук MacBook Air 13 M2 8/256', 'macbook-air-m2', '99990', 4,
     'Чип M2, 18 часов автономности, Retina-дисплей.',
     'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600'),

    ('audio', 'Наушники Sony WH-1000XM5', 'sony-wh-1000xm5', '28990', 15,
     'Полноразмерные с активным шумоподавлением, 30 ч работы.',
     'https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=600'),
    ('audio', 'Беспроводные наушники JBL Tune 520BT', 'jbl-tune-520bt', '4990', 30,
     'Накладные, Bluetooth 5.3, 57 часов автономности.',
     'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600'),
    ('audio', 'Портативная колонка JBL Flip 6', 'jbl-flip-6', '9990', 18,
     'Водозащищённая IP67, мощный бас, 12 ч работы.',
     'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600'),

    ('bytovaya', 'Робот-пылесос Xiaomi Robot Vacuum X20+', 'xiaomi-robot-x20', '24990', 7,
     'Сухая и влажная уборка, лидар, приложение Mi Home.',
     'https://images.unsplash.com/photo-1603712725038-e9334875041e?w=600'),
    ('bytovaya', 'Микроволновая печь Samsung MS23K3515', 'samsung-ms23k3515', '8990', 14,
     '23 л, гриль, керамическое покрытие камеры.',
     'https://images.unsplash.com/photo-1584568694244-14fb0341596d?w=600'),
    ('bytovaya', 'Электрочайник Polaris PWK 1772CG', 'polaris-pwk-1772', '2490', 25,
     '1.7 л, двойные стенки, подсветка, защита от перегрева.',
     'https://images.unsplash.com/photo-1563379926815-9663e4a4fa1d?w=600'),
    ('bytovaya', 'Умная лампа Xiaomi LED Smart Bulb', 'xiaomi-smart-bulb', '1990', 40,
     'Регулировка яркости и температуры, Wi-Fi, Алиса.',
     'https://images.unsplash.com/photo-1550985616-1526533b5244?w=600'),
    ('bytovaya', 'Кофемашина DeLonghi Magnifica S', 'delonghi-magnifica-s', '39990', 6,
     'Автоматическая, капучинатор, кофейные зёрна.',
     'https://images.unsplash.com/photo-1575037614948-37f44f4a1e9b?w=600'),
]


class Command(BaseCommand):
    help = 'Наполняет каталог «ТехноДом» тестовыми категориями и товарами'

    def handle(self, *args, **options):
        cat_map = {}
        for name, slug in CATEGORIES:
            cat, created = Category.objects.get_or_create(
                slug=slug, defaults={'name': name}
            )
            cat_map[slug] = cat
            self.stdout.write(
                f"{'+' if created else '='} Категория: {name}"
            )

        for cat_slug, name, slug, price, stock, desc, img in PRODUCTS:
            prod, created = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    'category': cat_map[cat_slug],
                    'name': name,
                    'description': desc,
                    'price': Decimal(price),
                    'stock': stock,
                    'image': img,
                    'is_available': True,
                },
            )
            self.stdout.write(
                f"{'+' if created else '='} Товар: {name} — {price} ₽"
            )

        self.stdout.write(self.style.SUCCESS(
            f'\nГотово! Категорий: {Category.objects.count()}, '
            f'товаров: {Product.objects.count()}.'
        ))