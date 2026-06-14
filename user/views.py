from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm #already contains:username,password1, password2,password validation
from django.contrib.auth.forms import AuthenticationForm #checks if username exists,password correct
from django.contrib.auth import login, logout #creates sessions
from django.contrib.auth.decorators import login_required


def signup_view(request):

    if request.method == 'POST':

        print("POST REQUEST RECEIVED")#terminal only

        form = UserCreationForm(request.POST)

        if form.is_valid():

            print("FORM IS VALID")#terminal only

            form.save()

            return redirect('login')

        else:

            print(form.errors)#terminal only

    else:
        form = UserCreationForm()

    return render(request, 'user/signup.html', {'form': form})

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('post_list')

    else:
        form = AuthenticationForm()

    return render(request, 'user/login.html', {'form': form})


@login_required # If a user isn't logged in, they are immediately kicked out and sent to the login page
def home_view(request):
    return render(request, 'user/home.html')


def logout_view(request):

    logout(request)#deletes that session cookie from both the browser and your database

    return redirect('login')