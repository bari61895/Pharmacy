from django.db import models

# Create your models here.
class Medicine(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    img = models.ImageField(upload_to='medicines/', null=True, blank=True)

    def __str__(self):
        return self.name