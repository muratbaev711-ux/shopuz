from django.contrib import admin
from .models import Product, Category

admin.site.register(Category)

@admin.register(Product)
class Productadmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('name',)