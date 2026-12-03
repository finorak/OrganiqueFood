from django.db import models

from organiqueFood.models import ProductsFilter

class Category(models.Model):
    name = models.CharField(max_length=20)
    img = models.ImageField(upload_to="media")

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=50, blank=False)
    desctptions = models.CharField(max_length=200)
    img = models.ImageField(upload_to="media", blank=False)
    category = models.ForeignKey(Category, related_name="kinds", on_delete=models.SET_NULL, null=True)
    price = models.DecimalField(max_digits=2000, blank=False, null=False, decimal_places=2)
    discount = models.DecimalField(max_digits=2000, blank=True, null=True, decimal_places=2)
    popularity = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    filters = models.ForeignKey(ProductsFilter, related_name="filter", on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.name} {self.price}Ar"

class isSold(models.Model):
    sold = models.BooleanField(default=False)
    itemName = models.ForeignKey(Product, related_name="sold", on_delete=models.SET_DEFAULT, default=None)

    def __str__(self):
        if not self.sold:
            return f"{self.itemName} not sold"
        else:
            return f"{self.itemName} sold"
