from django.db import models
import os

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, blank=False)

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

    class Meta:
        verbose_name_plural = "Groceries"


    def __str__(self):
        return self.name