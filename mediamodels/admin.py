from django.contrib import admin

from .models import Category, Product, isSold

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(isSold)