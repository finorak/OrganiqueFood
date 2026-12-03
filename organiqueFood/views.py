from django.shortcuts import render
from mediamodels.models import Product, Category
from organiqueFood.models import ProductsFilter

from django.db.models import Q

def index(request):
    filters = ProductsFilter.objects.all()
    products = Product.objects.all()[0:8]
    categorys = Category.objects.all()

    ctx = {
        'products': products,
        'categorys': categorys,
        'filters': filters
    }
    return render(request, "organiqueFood/index.html", ctx)

def AllProducts(request):
    filters = ProductsFilter.objects.all()
    if request.method == "POST":
        searched = request.POST.get("searched") 
        products = Product.objects.filter(
                Q(name__icontains=searched)
            ).order_by("name")
        searched_count = products.count()

        ctx = {
            "products": products,
            'searched': searched,
            'searched_count': searched_count,
            'filters': filters
        }
        if searched_count > 0:
            return render(request, "organiqueFood/all_products.html", ctx)
        else:
            return render(request, "organiqueFood/product_not_Found.html", {'searched': searched})
    products = Product.objects.all().order_by("discount")
    ctx = {
        "products": products
    }
    return render(request, "organiqueFood/all_products.html", ctx)


# def ProductFiltring(request, pk):
#     pk = int(pk)
#     products = Product.objects.filter(filters=pk)
#     ctx = {
#             'products': products
#         }
    
#     return render(request, "organiqueFood/all_products.html", ctx)