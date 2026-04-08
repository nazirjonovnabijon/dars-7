from django.shortcuts import render
from .models import Brand , Cars

def home(request):
    cars = Cars.objects.all()
    brands = Brand.objects.all()

    context = {
        "cars" : cars,
        "brands" : brands
    }

    return render(request , "main/index.html" , context)


def detail(request , car_id):

    car = Cars.objects.get(id= car_id)

    context = {
        "car" : car
    } 

    return render(request , "main/detail.html" , context)

def car_by_brand(request , brand_id):

    brands = Brand.objects.all()
    cars = Cars.objects.filter(brand_id = brand_id)

    context = {
        'brands' : brands,
        "cars ":cars
    }

    return render(request , "main/index.html" , context)