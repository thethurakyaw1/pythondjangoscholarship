from multiprocessing import context

from django.shortcuts import render, HttpResponse

# Create your views here.

def about(request) :
    return HttpResponse('This is the about page, from view.py')
def about(request) :
    return render(request, 'about.html')

def homepage(request) :
    title= 'My Blog Title'
    contex = {
        'abc': title,
        'name': 'Thura Kyaw'
    }
    return render(request, 'home.html', contex)

def price(request) :
    return render(request, 'price.html')