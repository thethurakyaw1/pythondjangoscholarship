from django.db import models

# Create your models here.

class Category(models.Model) :
    Category_name = models.CharField(max_length=50)
    created_date = models.DateTimeField()

    def __str__(self):
        return self.Category_name

class Myblog(models.Model) :
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    post_body = models.TextField()
    created_date = models.DateField()

    def __str__(self):
        return self.title
    

# Day 8

class PostData(models.Model):
    title = models.CharField(max_length=50)
    post_body = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

