from django.shortcuts import render
from .models import Forms


def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")



def forms(request):
    if request.method == 'post':
        name =request.post.get('name')
        age =request.post.get('age')
        dob =request.post.get('dob')
        Forms.objects.Create(name=name,age=age,dob=dob)
    return render(request,"Forms.html")


def result(request):
    
    result=Forms.objects.all()

    return render(request,'result.html',{"result":result})



def form_edit(request):
    return render(request,"form_edit.html")
# Create your views here.
