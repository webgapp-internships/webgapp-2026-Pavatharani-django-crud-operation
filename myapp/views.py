from django.shortcuts import render,redirect
from .models import Forms


def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")



def forms(request):
    if request.method == 'POST':
        name =request.POST.get('name')
        age =request.POST.get('age')
        dob =request.POST.get('dob')
        Forms.objects.create(name=name,age=age,dob=dob)
    return render(request,"forms.html")


def result(request):
    
    result=Forms.objects.all()

    return render(request,'result.html',{"result":result})



def form_edit(request,id):
    edit=Forms.objects.filter(id=id)
    if request.method == 'POST':
        name =request.POST.get('name')
        age =request.POST.get('age')
        dob =request.POST.get('dob')
        Forms.objects.filter(id=id).update(name = name,age = age,dob = dob)
    return render(request,'form_edit.html',{"edit":edit})


def form_delete(request,id):
    delete=Forms.objects.filter(id=id)
    delete.delete()
    return redirect("result")
# Create your views here.
