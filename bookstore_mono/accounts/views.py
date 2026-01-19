from django.shortcuts import render, redirect
from .models import Customer


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        Customer.objects.create(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            customer = Customer.objects.get(
                username=username,
                password=password
            )
            request.session['customer_id'] = customer.id
            return redirect('book_list')
        except Customer.DoesNotExist:
            error = "Sai tài khoản hoặc mật khẩu"

    return render(request, 'accounts/login.html', {'error': error})
