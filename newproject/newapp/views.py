from django.shortcuts import render,get_object_or_404,HttpResponse,redirect
from .models import student
from .models import car,image
from django.contrib import messages
from django.contrib.auth import authenticate


# Create your views here.
l=[]
def register(request):
    if request.method =="POST":
        name=request.POST['name']
        age=request.POST['age']
        phonenum=request.POST['ph_no']
        n={name:'name',age:'age',phonenum:'ph_no'}
        l.append(n)
    r={'d':l}
    return render(request,'index.html',r)


def school(request):
    if request.method =="POST":
        name=request.POST['name']
        age=request.POST['age']
        n=student.objects.create(name=name,age=age)
        n.save()
    return render(request,'child.html')    

def cars(request):
    if request.method=="POST":
        brand=request.POST['brand']
        model=request.POST['model']
        year=request.POST['year']
        photo=request.FILES['pic']
        p=car.objects.create(brand=brand,model=model,year=year,pic=photo)
        p.save()
        messages.success(request,'successfull...')
    return render(request,'cars.html')


def viewcars(request):
    ab=car.objects.all()
    return render(request,'viewcar.html',{'n':ab})


def editcar(request,id):
    b=get_object_or_404(car,id=id)
    if request.method =="POST":
        brand=request.POST['brand']
        model=request.POST['model']
        year=request.POST['year']
        b.brand=brand
        b.model=model
        b.year=year
        b.save()
    b=car.objects.filter(id=id)
    l={'b':b}
    HttpResponse('updated')
    # return redirect('view.html')
    return render(request,'edit.html',l)


def delete(request,id):
    car.objects.filter(id=id).delete()
    return redirect('viewcars')


# def picture(request):
#     # if len(request.FILES)>0:
#     photo=request.FILES['photo']
#     # else:
#     #     messages.info(request,'no image')
#     m=image(photo=photo)
#     m.save()
#     return render(request,'photos.html')        


def testlog(request):
    if 'name' in request.session:
         return redirect('viewcars')
    if request.method =='POS T':
        name=request.POST['name']
        age=request.POST['age']
        user=authenticate(request,name=name,age=age)
        if user is not None:
            request.session['name']=name
            messages.info(request,'logged in successfully')
            return redirect('viewcars')
        else:
            messages.info(request,'user not found')
    return render(request,'testlog.html')
