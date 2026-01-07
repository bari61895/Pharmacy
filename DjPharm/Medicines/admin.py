from django.contrib import admin
from .models import *

# Register your models here.
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')
    search_fields = ('name',)
    list_filter = ('price', 'stock')

admin.site.register(Medicine, MedicineAdmin)
admin.site.register(Order)
admin.site.register(OrderItem)