from django.shortcuts import render

def home(request):
    context = {
        "home_page": "Home page",
        "user_name": "Damian"
    }
    return render(request, 'home.html', context)  # 👈 context added

def about(request):
    context = {
        "about_page": "About Page",
        "is_admin":False
    }
    return render(request, 'about.html', context)  # 👈 context added
