from django.shortcuts import render ,redirect
from .models import Task
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt



# Create your views here.
def first_html_page(request):
    return render(request,'first_html_page.html')
def page (request):
    return render(request,'login.html')

def task(request):
    return render(request,'Task.html') 

def home(request):
    return render(request,'home.html')

def register(request):
    return render(request,'register.html') 

def calculator(request):
    return render(request,'calculator.html') 

def js(request):
    return render(request,'js.html')
def cal(request):
    return render(request,'cal.html')

def portifolio(request):
    return render(request,'portifolio.html')

def task(request):
    all_tasks=Task.objects.all()
    print(all_tasks.values())
    if request.method == 'GET':
        return render(request,'task.html',context={'task':all_tasks})
    elif request.method == 'POST':
        print(request.POST)
        data=request.POST

        
        task_name=data.get('task_name',"")
        due_date=data.get('due_date',"")
        new_tasks=Task.objects.create( task_name=task_name,
        due_date=due_date)
        print(new_tasks)
        new_tasks.save()
        return render(request,'task.html',context={'task':all_tasks})



def register(request):
        if request.method=='GET':
            return render(request,'register.html')
        if request.method == 'POST':
            data=request.POST
            username=data.get('email','')    
            first_name=data.get('First_name',' ')
            last_name=data.get('Last_name',' ')
            password=data.get('Password',' ')
            if len(first_name)<=1:
                return render(request,'register.html',context={'error':'first_name cannot be 1 letter'})
            new_user=User.objects.create(username=username,first_name=first_name,last_name=last_name)
            new_user.set_password(password)
            new_user.save()
            return redirect('login-page')
        

def page(request):
    if request.method=='GET':
        return render(request,'login.html')
    if request.method=='POST':
        data=request.POST
        username=data.get('email')
        password=data.get('password')
        t_user=User.objects.filter(username=username)
        if len(t_user)==0:
            return render(request,'login.html',context={'error':'user not found'})

    t_user=t_user[0] 
    valid=t_user.check_password(password)
    if not valid:
            return render(request,'login.html',context={'error':'invalid password'})
    login(request,t_user)
    return redirect('task-page')


def get_tasks(request):
    task_name=Task.objects.all().values()
    return JsonResponse({"task_name":list(task_name)})

@csrf_exempt
def is_delete(request):
    if request.method=='DELETE':
        params=request.GET
        task_id=params.get("task_id")
        if task_id is None:
         return JsonResponse({"status":"task_id is required"},status=400)
        objs=Task.objects.filter(id=task_id)
        objs.delete()
        return JsonResponse({"status":"ok"})
    

@csrf_exempt
def is_put(request):
    if request.method=='PUT':
        return JsonResponse({"status":"ok   "})

    

    
    







