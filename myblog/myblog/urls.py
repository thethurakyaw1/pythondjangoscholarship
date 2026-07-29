"""
URL configuration for myblog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse

from mytask import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about),
    path('', lambda request: HttpResponse('မင်္ဂလာပါ! ဒါကတော့ Home Page ဖြစ်ပါတယ်။')),
    path('home/', views.homepage),
    path('price/', views.price),
    path('save_blog/', views.save_blog),
    # Day 4
    path('filterblog/', views.filter_blog, name='filterblog'),
    path('blog/', views.blog, name='blog'),
    # Day 5
    path('createblog/', views.createblog),  
    path('createblogview/', views.createblog, name='createblogview'),  # Add this line for the createblog view
    
    # Day 6
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),

    # Day 8
    path("api-auth/", include("rest_framework.urls")),
    path("postdata/", views.postdata_list, name="postdata_list"),
    
]

 
