    


import django
from django.http import JsonResponse
from django.shortcuts import render, redirect

import mytask

from .forms import MyBlogModelForm, RegisterForm
from mytask.models import Category, Myblog, PostData
# generic class-based views
from django.views.generic import CreateView

# Day 6
from django.contrib.auth import authenticate, login, logout
# Day 7  Username and Password Authentication
from django.contrib.auth.decorators import login_required

# Day 8
from .serializers import PostDataSerializer
from .models import PostData
from rest_framework import status
from rest_framework.decorators import api_view


# Create your views here.

def about(request) :
    return django.shortcuts.HttpResponse('This is the about page, from view.py')
def about(request) :
    return django.shortcuts.render(request, 'about.html')

def homepage(request) :
    title= 'My Blog Title'
    contex = {
        'abc': title,
        'name': 'Thura Kyaw'
    }
    return django.shortcuts.render(request, 'home.html', contex)

def price(request): 
    return django.shortcuts.render(request, 'price.html')

def createblog(request):
    return django.shortcuts.render(request,'createblog.html')

def save_blog(request):
    # save blog logic here
    cate = request.POST.get('category')
    Category.objects.create(category_name=cate)
    return django.shortcuts.render(request, 'createblog.html') 

# Day 4
def filter_blog(request):
    cat_id = 1 
    cat_obj = Category.objects.get(id=cat_id)  # Drink
    filter_data = Myblog.objects.filter(category=cat_obj)
    context = {"blogs": filter_data}
    return django.shortcuts.render(request, 'home.html', context)

# Day 4 (Homework)
@login_required(login_url='/login/')
def blog(request):
    return django.shortcuts.render(request, 'blog.html')


# Day 5 
@login_required(login_url='/login/')
def createblog(request):
    form = MyBlogModelForm() 
    if request.method == 'POST':
        form = MyBlogModelForm(request.POST)
        if form.is_valid():
            form.save()
            return django.shortcuts.redirect('/')
    context = {"fm": form}
    return django.shortcuts.render(request, 'createblog.html', context)

# CRUD get, post, put, delete
# API : 13.34.456.55/api/ [GET, POST, PUT, DELETE]



class MyBlogviews:
     def get(self, request):
         blogs = Myblog.objects.all()
         context = {"blogs": blogs}
         return django.shortcuts.render(request, 'home.html', context)
     def post(self, request):
            title = request.POST.get('title')
            pobody = request.POST.get('post_body')
            date = request.POST.get('created_date')
            cate = request.POST.get('category')
            cat_obj = Category.objects.get(category_name=cate)
            Myblog.objects.create(title=title, post_body=pobody, created_date=date, category=cat_obj)
            return django.shortcuts.redirect('/')


class CreateBlogview(CreateView): 
    template_name = 'createblog.html'
    model = Myblog
    form_class = MyBlogModelForm
    success_url = '/' 

    # Render the form for GET requests
    def get(self, request, *args, **kwargs):
        form = self.get_form_class()()
        context = {"fm": form}
        return render(request, self.template_name, context)

    # Handle form submission for POST requests
    def post(self, request, *args, **kwargs):
        form = self.get_form_class()(request.POST)
        if form.is_valid():
            return self.form_valid(form)
        return self.form_invalid(form)

    def form_valid(self, form):
        # Save the instance and redirect to success URL
        obj = form.save()
        return redirect(self.get_success_url())

    def form_invalid(self, form):
        # Re-render the template with validation errors
        context = {"fm": form}
        return render(self.request, self.template_name, context)

    def get_success_url(self):
        return self.success_url

    def get_form_class(self):
        return self.form_class

    def get_template_names(self):
        return [self.template_name]

# Day 6
def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        fm = RegisterForm(request.POST)
        if fm.is_valid():
            fm.save()
            staff_status = fm.cleaned_data["is_staff"]   # staff status ကို form မှာထည့်ထားတဲ့အတိုင်း database ထဲသို့ save လုပ်ပေးမယ်
            return redirect('/')
        else:              # form ဖြည့်တဲ့အခါ Constistency error ဖြစ်နေတဲ့အခါမှာ 
            print(fm.errors) #error message ကို console မှာ print ထုတ်ပေးမယ်
            return render(request, 'register.html', {'fm': fm})
    context = {"fm": form}
    return render(request, 'register.html', context)

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return redirect('/register/')
    return render(request, 'login.html')

# Day 7 
class LoginRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/login/')
        return super().dispatch(request, *args, **kwargs)
    def price(request):
        return render(request, 'price.html')
    
class ManagerRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_superuser:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# Day 8 Serializer and API View
@api_view(["GET"])
def postdata_list(request):
    if request.method == 'GET':
        postdata = PostData.objects.all()
        serializer = PostDataSerializer(postdata, many=True)
        return JsonResponse(serializer.data, safe=False)

 
    
  
    