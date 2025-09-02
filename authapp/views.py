from django.shortcuts import render
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def base(request):
    return render(request,'testapp/base.html')
@login_required
def home(request):
    return render(request,'testapp/home.html')
@login_required
def python(request):
    return render(request,'testapp/python.html')
@login_required
def sql(request):
    return render(request,'testapp/sql.html')
@login_required
def apti(request):
    return render(request,'testapp/aptitude.html')
def login(request):
    return render(request,'Registration/login.html')
def logout(request):
    return render(request,'testapp/logout.html')
