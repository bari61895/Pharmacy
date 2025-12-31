from django.shortcuts import render, redirect
from .models import Medicine
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Create your views here.
def home(request):
    return render(request, 'index.html')

def medicines(request):
    medicines_list = Medicine.objects.all()
    
    # Get filter parameters
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', 'all')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    sort_by = request.GET.get('sort', 'name')
    in_stock = request.GET.get('in_stock', 'false')
    
    # Apply search filter
    if search_query:
        medicines_list = medicines_list.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Apply price filters
    if min_price:
        try:
            medicines_list = medicines_list.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            medicines_list = medicines_list.filter(price__lte=float(max_price))
        except ValueError:
            pass
    
    # Apply stock filter
    if in_stock == 'true':
        medicines_list = medicines_list.filter(stock__gt=0)
    
    # Apply sorting
    if sort_by == 'price_low':
        medicines_list = medicines_list.order_by('price')
    elif sort_by == 'price_high':
        medicines_list = medicines_list.order_by('-price')
    elif sort_by == 'name':
        medicines_list = medicines_list.order_by('name')
    elif sort_by == 'newest':
        medicines_list = medicines_list.order_by('-id')
    
    context = {
        'medicines': medicines_list,
        'search_query': search_query,
        'category_filter': category_filter,
        'min_price': min_price,
        'max_price': max_price,
        'sort_by': sort_by,
        'in_stock': in_stock,
        'total_count': medicines_list.count()
    }
    return render(request, 'medicines.html', context)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})