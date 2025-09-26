from django.contrib import admin

from catalogue.models import Brand, Category, Product


# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    search_fields = ["title", 'category__title', 'brand__title']


admin.site.register(Brand)
admin.site.register(Category)
admin.site.register(Product, ProductAdmin)
