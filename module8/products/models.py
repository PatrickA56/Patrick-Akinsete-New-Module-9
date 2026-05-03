from django.db import models 

class Category(models.Model):
    name = models.CharField(max_length=100)    # short text, max 100 characters 
    description = models.TextField(blank=True)  # long text, optional 

    def __str__(self):
        # This controls how the category shows in admin panel
        return self.name 


class Product(models.Model):   # Use singular 'Product' for clarity
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # e.g. 25000 
    stock = models.IntegerField(default=0)   # start at 0 
    is_available = models.BooleanField(default=True)   # True or False 
    created_at = models.DateTimeField(auto_now_add=True)  # auto-set when created 

    # Link each product to ONE category 
    # If category is deleted, all its products are deleted as well (CASCADE)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    def __str__(self):
        return self.name
