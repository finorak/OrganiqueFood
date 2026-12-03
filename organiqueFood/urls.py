from django.urls import path
from . import views as organique_views

urlpatterns = [
    path("", organique_views.index, name="index"),
    path("products/", organique_views.AllProducts, name="product-viewer"),
    # path("filter/<int:pk>/", organique_views.ProductFiltring, name="products-filter")
]