from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,CartItem

def home(request):
    query = request.GET.get('q')
    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'home.html', {'products': products})


def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    item, created = CartItem.objects.get_or_create(product=product)

    if not created:
        item.quantity += 1
    item.save()

    return redirect('cart')