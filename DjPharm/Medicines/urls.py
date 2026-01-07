from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('medicines/', views.medicines, name='medicines'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('cart/', views.cart, name='cart'),
    path('update_item/', views.updateItem, name='update_item'),
]