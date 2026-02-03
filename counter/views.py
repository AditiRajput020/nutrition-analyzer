from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm




#f5cd2bce57b54e15a8f3e4f6a77008b1
# Create your views here.

@login_required(login_url='/login/')
def home(request):
    import requests
    import json

    if request.method == 'POST':
        query = request.POST['query']
        spoonacular_api_key = 'f5cd2bce57b54e15a8f3e4f6a77008b1'

        # Spoonacular API to get recipe + basic nutrition
        api_url = f"https://api.spoonacular.com/recipes/complexSearch?query={query}&addRecipeNutrition=true&number=1&apiKey={spoonacular_api_key}"
        response = requests.get(api_url)

        try:
            data = response.json()
            recipe = data['results'][0] if data.get('results') else {}
        except Exception as e:
            recipe = {}
            print("Spoonacular API Error:", e)

        return render(request, 'home.html', {
            'recipe': recipe,
            'query': query,
        })

    return render(request, 'home.html')
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')