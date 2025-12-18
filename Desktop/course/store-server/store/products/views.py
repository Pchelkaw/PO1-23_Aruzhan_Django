from django.shortcuts import render, HttpResponseRedirect
from django.contrib.auth.decorators import login_required

from products.models import  ProductCategory, Product, Basket
from django.core.paginator import Paginator
from users.models import User
# Create your views here.

def index(request):
    context = {'title': 'Store'}
    return render(request,'products/index.html')

def products(request, category_id=None,page_number=1):
    products = Product.objects.filter(category_id=category_id) if category_id else Product.objects.all()
    per_page = 4 
    paginator = Paginator(products, per_page)
    products_paginator = paginator.page(page_number)
    context = {
        'title': 'Store - Каталог',
        'categories': ProductCategory.objects.all(),
        'products': products_paginator,
        'is_paginated': paginator.num_pages > 1,
        }
    return render(request,'products/products.html', context)

@login_required
def basket_add(request, product_id):
    products = Product.objects.get(id=product_id)
    baskets = Basket.objects.filter(user=request.user, product=products)
    
    if not baskets.exists():
        Basket.objects.create(user=request.user, product=products, quantity=1)
    else:
        basket = baskets.first()
        basket.quantity += 1
        basket.save()
        
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))    

@login_required
def basket_remove(request, basket_id):
    basket = Basket.objects.get(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))