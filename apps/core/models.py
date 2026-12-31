from django.db import models
import os

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, blank=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name
    
def grocery_image_upload_path(instance, filename):
    category_name = instance.category.name.lower().replace(" ", "_")
    return os.path.join("groceries", category_name, filename)

class Grocery(models.Model):
    name = models.CharField(max_length=150, unique=True, blank=False)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="groceries")
    image = models.ImageField(upload_to=grocery_image_upload_path)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)
    is_perishable = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Groceries"


    def __str__(self):
        return self.name


class Island(models.Model):
    name = models.CharField(max_length=150, unique=True, blank=False)
    postal_code = models.CharField(max_length=50)

    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Islands"
    
    
    def __str__(self):
        return self.name