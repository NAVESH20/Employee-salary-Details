from django.shortcuts import render

from .models import employee,pro


def home(request):
    return render (request,"home.html")

def Postdata(request):
    name=request.POST.get("name")
    salary=request.POST.get("salary")
    expericence=request.POST.get("expericence")
    s=int(salary)
  
    if int(expericence) == 1 :
        bounce = s*10/100
    elif int(expericence) == 2:
        bounce = s*20/100
    elif int(expericence) == 3:
        bounce = s*30/100
    elif int(expericence) >= 4:
        bounce =s*50/100
    else :
        bounce = 0 
        print("name",name,"salary",salary,"expericence",expericence,"bounce",bounce)
    employee.objects.create(name=name,salary=salary,ex=expericence,bonus=bounce)
    print("name",name,"salary",salary,"expericence",expericence,"bounce",bounce)
    d={"name":name ,"salary":salary,"expericence":expericence,"bounce":bounce}
    return render(request,"emp_details.html",d)
    
def all(request):
    a=employee.objects.all()
    print(a)
    d={"a":a}
    return render(request,"all.html",d)

def search(request):
    name=request.GET["name"]
    a=employee.objects.filter(name=name).values()
    print(a)
    d={"a":a}
    return render(request,"all.html",d)
def updatedata(request):
    name=request.POST.get("name")
    salary=request.POST.get("salary")
    expericence=request.POST.get("expericence")
    employee.objects.filter(name=name).update(salary=salary,ex=expericence)
    msg=name+"data is updated"
    return render (request,"home.html",{"msg":msg})

def getdatas(request,id):
    print(id)
    x=employee.objects.get(id=id)
    d={"x":x}
    return render(request,"updatedatas.html",d)

def updatedatas(request):
    id=request.POST.get("id")
    name=request.POST.get("name")
    salary=request.POST.get("salary")
    expericence=request.POST.get("expericence")
    employee.objects.filter(id=id).update(salary=salary,ex=expericence,name=name)
    msg=name+"data is updated"
    return render (request,"home.html",{"msg":msg})

def deleted(request):
    name=request.POST.get("name")
    employee.objects.filter(name=name).delete()
    msg=name+"data is delete"
    return render (request,"home.html",{"msg":msg})

def addimage(request):
    return render(request,"image.html")

def image(request):
    name=request.POST.get("name")
    salary=request.POST.get("salary")
    expericence=request.POST.get("expericence")
    image=request.FILES.get("image")
    pro.objects.create(name=name,salary=salary,ex=expericence,image=image)
    return render (request,"image.html")

def allp(request):
    p=pro.objects.all()
    d={"all":p}
    return render(request,"all.html",d)