from django.shortcuts import render,redirect
from .models import Department,Doctor,Booking
from .forms import BookingForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Create your views here.

def home(request):
    return render(request,'home.html')



def department_list(request):
    dept=Department.objects.all()
    return render(request,'department.html',{'dept':dept})

def doctors_list(request):
    list=Doctor.objects.all()
    return render(request,'doctor_list.html',{'list':list})

# def patient_list(request):
#     form=BookingForm()
#     return render(request,'booking.html',{'form':form})

def patient_list(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Booking Successful")
            return redirect('homepage')
    else:
        form = BookingForm()

    return render(request, 'booking.html', {'form': form})


def Registration(request):
    if request.method=="POST":
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        confirm_password=request.POST['confirm_password']

    #     if password != confirm_password:
    #         messages.error(request,"password do not match")
    #         return redirect('register')
        
    #     if User.objects.filter(username=username).exists():
    #         messages.error(request,"username already exists")

    #     User.objects.create_user(username=username,email=email,password=password)
    #     messages.success(request,"Successfull")
        
    #     return redirect('login')
    # return render(request,'registration.html')

        if password != confirm_password:
            messages.error(request,"Password does not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect('register')

        User.objects.create_user(username=username,email=email,password=password)
        messages.success(request,"Registration Successful")
        return redirect('login')
    return render(request,'register.html')



def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user :
            login(request, user)
            return redirect('patient')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


