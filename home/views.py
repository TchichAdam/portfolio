from django.shortcuts import render
from django.contrib import messages
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Your Name'
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Your Email'
    }))
    message = forms.CharField(widget=forms.Textarea(attrs={
        'class': 'form-control',
        'placeholder': 'Your Message',
        'rows': 5
    }))

def home(request):
    projects = [
        {
            'title': 'Sports Facility Booking Platform',
            'description': 'MVC-based web application for managing and reserving sports fields, featuring a dedicated admin dashboard and a real-time user booking system.',
            'tags': ['Laravel', 'PHP', 'MySQL', 'JavaScript'],
            'github': 'https://github.com/TchichAdam/reservation-sport-laravel',
            # 'live': '#'
        },
        {
            'title': 'Coffee E-commerce Platform',
            'description': 'Comprehensive e-commerce web application equipped with a dynamic product catalog, an interactive shopping cart, and a secure back-end for order processing.',
            'tags': ['PHP', 'JavaScript', 'HTML', 'CSS'],
            'github': 'https://github.com/TchichAdam/harmonies-cofeeshop-',
            # 'live': '#'
        },
        {
            'title': 'Restaurant Management System',
            'description': 'A Java desktop application designed to efficiently manage restaurant activities, including orders, tables, clients, and menus[cite: 73, 74]. It is built using Object-Oriented Programming and an MVC architecture.',
            'tags': ['Java Swing', 'MySQL', 'OOP'],
            'github': 'https://github.com/TchichAdam/restaurant-management-java',
            # 'live': '#'
        },
        {
            'title': 'ManageraHub Recruitment Platform',
            'description': 'A centralized web recruitment platform connecting candidates and companies[cite: 391, 394]. It streamlines the hiring process by enabling businesses to publish job offers and allowing candidates to apply and track their applications.',
            'tags': ['Django', 'Python', 'MySQL'],
            'github': 'https://github.com/TchichAdam/managerahub-django',
            # 'live': '#'
        },
    ]
    
    skills = [
        'Python', 'Django', 'JavaScript', 'C++', 'HTML/CSS',
        'MySQL', 'Git', 'SQLServer', 'Java', 'Laravel'
    ]
    
    return render(request, 'home/index.html', {
        'projects': projects,
        'skills': skills
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Thank you for your message! I will get back to you soon.')
            form = ContactForm()
        else:
            messages.error(request, 'Please fill out all fields correctly.')
    else:
        form = ContactForm()
    
    return render(request, 'home/contact.html', {'form': form})