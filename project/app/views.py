from django.shortcuts import render,redirect
from .models import Student,Query
from django.urls import reverse
from urllib.parse import urlencode

# Create your views here.
def home(req):
    return render(req,'home.html')

def register(req):
    if req.method == 'POST':
        n = req.POST.get('name')
        e = req.POST.get('email')
        c = req.POST.get('contact')
        i = req.FILES.get('image')
        d = req.FILES.get('document')
        p = req.POST.get('pass')
        cp = req.POST.get('cpass')
        # print(n,e,c,i,d,p,cp)
        user = Student.objects.filter(email=e)
        if user:
            msg = "Email already exist"
            return render(req,'register.html',{'msg':msg})   
        else:
            if p==cp:
                data = {
                    'name':n,'email':e,'contact':c,'image':i,'document':d,'password':p
                }
                Student.objects.create(name=n,email=e,contact=c,image=i,document=d,password=p)
                return redirect('login')
            else:
                pmsg = "Password and Conform password not match"
                return render(req,'register.html',{'pmsg':pmsg})
    return render(req,'register.html')   

def login(req):
    if req.method == "POST":
        e = req.POST.get("email")
        p = req.POST.get("password")
        
        user = Student.objects.filter(email=e)
        if user:
            data = Student.objects.get(email=e)
            upass = data.password
            if upass == p:
                # url = reverse('dashboard')
                # data = urlencode({'id': data.id})
                # return redirect(f'{url}?{data}')
                req.session['id']=data.id
                url = reverse('dashboard')
                return redirect(f'{url}')
            else:
                msg = "Email and password not match"
                return render(req, 'login.html',{'pmsg':msg,'email':e})
        else:
            return redirect('register')
    return render(req,'login.html')

def dashboard(req):
    data = req.session.get('id',None)
    # pk = req.GET.get('id')
    if data:
        pk = req.session['id']
        user = Student.objects.get(id=pk)
        data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
        return render(req, 'dashboard.html',{'data':data})
    else:
        return redirect('login')

def logout(req):
    data =req.session.get('id',None)
    req.session.flush()
    return redirect('home')

def query(req):
    data = req.session.get('id',None)
    if data:
        pk = req.session['id']
        user = Student.objects.get(id=pk)
        data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
        return render(req, 'dashboard.html',{'data':data, 'query':'query'})
    else:
        return redirect('login')

def querydata(req):
    if req.method=="POST":  
        n = req.POST.get('name')
        e = req.POST.get('email')
        q = req.POST.get('query')
        print(n,e,q)
        Query.objects.create(name=n,email=e, query=q)
        pk = req.session['id']
        user = Student.objects.get(id=pk)
        data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
        return render(req, 'dashboard.html',{'data':data})
    

def showquery(req):
    pk = req.session['id']
    user = Student.objects.get(id=pk)
    data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
    e = user.email
    allquery = Query.objects.filter(email=e)
    return render(req, 'dashboard.html',{'data':data, 'allquery':allquery})
    
def delete(req, qpk):
    data = Query.objects.get(id = qpk)
    data.delete()
    pk = req.session['id']
    user = Student.objects.get(id=pk)
    data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
    e = user.email
    allquery = Query.objects.filter(email=e)
    return render(req, 'dashboard.html',{'data':data, 'allquery':allquery})
    
def edit(req,qpk):
    olddate = Query.objects.get(id = qpk)
    pk = req.session['id']
    user = Student.objects.get(id=pk)
    data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
    return render(req, 'dashboard.html',{'data':data, 'edit':olddate})


def update(req, qpk):
    if req.method=='POST':
        olddate = Query.objects.get(id = qpk)
        update_query=req.POST.get('query')
        olddate.query = update_query
        olddate.save()
        pk = req.session['id']
        user = Student.objects.get(id=pk)
        data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
        e = user.email
        allquery = Query.objects.filter(email=e)
        return render(req, 'dashboard.html',{'data':data, 'allquery':allquery})
    


def search(req):
    if req.method=="POST":
        search_value = req.POST.get('search')
        pk = req.session['id']
        user = Student.objects.get(id=pk)
        data = {'name':user.name,'email':user.email,'contact':user.contact,'image':user.image,'document':user.document,'password':user.password}
        e = user.email
        allquery=Query.objects.filter(query__icontains=search_value, email__icontains=e)
        return render(req, 'dashboard.html',{'data':data, 'allquery':allquery})
        