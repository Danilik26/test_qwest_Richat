from django.shortcuts import render, redirect
from django.views import View

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from user_worck.forms import LoginUserForm
# Create your views here.

class RegisterUser(View):

    def get(self, request):
        form = UserCreationForm()
        context = {
            "form":form
        }
        return render(request, "user_worck/register_user.html", context)
    
    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
        
class LoginUser(View):

    def get(self, request):
        form = LoginUserForm()
        context = {
            "form":form
        }
        return render(request, "user_worck/login_user.html", context)
    
    def post(self, request):
        form = LoginUserForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username = form.cleaned_data["username"], password = form.cleaned_data["password1"])
            if user:
                login(request, user)
                return redirect("home")
            
@login_required
def logout_user(request):
    logout(request)
    return redirect("home")