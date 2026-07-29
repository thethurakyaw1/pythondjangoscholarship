from django.contrib import admin
from .models import *

# Register your models here.
class MyBlogAdmin(admin.ModelAdmin):
    list_display = ['category', 'title', 'created_date']

# class PostDataAdmin(admin.ModelAdmin):
#         list_display = ['title', 'post_body']
admin.site.register(Category)
admin.site.register(Myblog, MyBlogAdmin)
# Day 8
admin.site.register(PostData)
