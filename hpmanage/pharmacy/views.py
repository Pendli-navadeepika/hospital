from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import doctor
from .models import patient 
# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Pharmacy Management System.")

def add_doctor(request):
    name = request.POST.get('name')
    age = request.POST.get('age')   
    gender = request.POST.get('gender')
    specialization = request.POST.get('specialization')     
    contact_number = request.POST.get('contact_number')
    email = request.POST.get('email')   
    address = request.POST.get('address')
    hire_date = request.POST.get('hire_date')   
    salary = request.POST.get('salary') 
    new_doctor = doctor(
        name=name,
        age=age,
        gender=gender,
        specialization=specialization,     
        contact_number=contact_number,
        email=email,
        address=address,
        hire_date=hire_date,
        salary=salary
    )   
    new_doctor.save()
    return HttpResponse("Doctor added successfully.")
def list_doctors(request):
    return render(request, 'doctor.html')
def add_patient(request):
    name = request.POST.get('name')
    age = request.POST.get('age')   
    gender = request.POST.get('gender')
    contact_number = request.POST.get('contact_number')    
    disease = request.POST.get('disease')
    address = request.POST.get('address')
    admitted_date = request.POST.get('admitted_date') 
    discharge_date = request.POST.get('discharge_date') 
    new_patient = patient(
        name=name,
        age=age,
        gender=gender,
        contact_number=contact_number,
        disease=disease,
        address=address,
        admitted_date=admitted_date,
        discharge_date=discharge_date 
    )   
    new_patient.save()
    return HttpResponse("Patient added successfully.")  
def list_patients(request):
    return render(request, 'patient.html')
def show_doctors(request):
    doctors = doctor.objects.all()
    return render(request, 'showdoctors.html',{'doctors':doctors})
def show_patients(request):
    patients = patient.objects.all()
    return render(request, 'showpatients.html',{'patients':patients})
def dashboard(request):
    return render(request, 'dashboard.html')