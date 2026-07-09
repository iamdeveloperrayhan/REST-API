from django.db import models

# Create your models here.

class BookList(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    published_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Title is <{self.title}> and author is <{self.author}>"