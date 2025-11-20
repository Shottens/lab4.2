from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def index(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

def add_product(request):
    if request.method == 'POST':
        name = request.POST['name']
        price = float(request.POST['price'])
        Product.objects.create(name=name, price=price)
        return redirect('index')
    return render(request, 'add.html')

def edit_product(request, id):
    product = get_object_or_404(Product, pk=id)
    if request.method == 'POST':
        product.name = request.POST['name']
        product.price = float(request.POST['price'])
        product.save()
        return redirect('index')
    return render(request, 'edit.html', {'product': product})

def delete_product(request, id):
    product = get_object_or_404(Product, pk=id)
    product.delete()
    return redirect('index')
