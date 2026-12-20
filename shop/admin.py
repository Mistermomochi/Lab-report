from django.contrib import admin
from django.db.models import Sum, Count, F
from django.utils import timezone
from .models import Category, Product, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('price', 'stock', 'is_available')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('price',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyer', 'first_name', 'last_name', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('first_name', 'last_name', 'phone')
    inlines = [OrderItemInline]
    readonly_fields = ('total_price', 'created_at', 'updated_at')

    def save_model(self, request, obj, form, change):
        if change:
            old = Order.objects.get(pk=obj.pk)
            if old.status != Order.STATUS_CANCELED and obj.status == Order.STATUS_CANCELED:
                for item in obj.items.all():
                    Product.objects.filter(id=item.product_id).update(
                        stock=F('stock') + item.quantity
                    )
        super().save_model(request, obj, form, change)


class ShopAdminSite(admin.AdminSite):
    site_header = 'ТехноДом — администрирование'
    site_title = 'ТехноДом'
    index_title = 'Панель управления'
    index_template = 'admin/technodom_index.html'

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        today = timezone.now().date()
        extra_context['stats'] = {
            'orders_by_status': Order.objects.values('status').annotate(count=Count('id')),
            'revenue_today': Order.objects.filter(
                status=Order.STATUS_PAID, created_at__date=today
            ).aggregate(total=Sum('total_price'))['total'] or 0,
            'orders_today': Order.objects.filter(created_at__date=today).count(),
            'total_products': Product.objects.filter(is_available=True).count(),
        }
        return super().index(request, extra_context)


admin_site = ShopAdminSite(name='technodom_admin')
admin_site.register(Category, CategoryAdmin)
admin_site.register(Product, ProductAdmin)
admin_site.register(Order, OrderAdmin)