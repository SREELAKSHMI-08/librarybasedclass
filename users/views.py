from django.shortcuts import render,redirect
from django.http import HttpResponse
# Create your views here.
# def Register(request):
#
#     return HttpResponse("Register")
#
# def userlogin(request):
#
#     return HttpResponse("User login")


from django.views import View
# def userlogout(request):
#
#     return redirect('users:userlogin')

# def Register(request):
#     return render(request, 'Register.html')
from users.forms import SignupForm
class Register(View):
    def post(self,request):
        form_instance = SignupForm(request.POST, request.FILES)
        if form_instance.is_valid():
             form_instance.save() #for making the code simpler
        return redirect('users:userlogin')
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request, 'Register.html',context)
from users.forms import LoginForm
from django.contrib.auth import login, authenticate, logout

# def userlogin(request):
#     return render(request, 'userlogin.html')
from django.contrib import messages
class Userlogin(View):
    def get(self,request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'userlogin.html', context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data #data after validation
            print(data)
            u=data['username']#reads the username from cleaned data and assigns to variable u
            p=data['password']#reads the password from cleaned data and assigns to variable p
                          #authenticate/login/logout ---built in functions defined inside contrib.auth import login,authenticate
            user=authenticate(username=u,password=p)

            if user:
                login(request,user)#adds the user into current session
                return redirect('books:Home')
            else:
               messages.error(request,' Invaild user credentials')
               return redirect('users:userlogin')
class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('users:userlogin')