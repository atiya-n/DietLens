from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View

from user_app.forms import UserregisterForm, Forgotemailform, OtpVerifyform, ResetPasswordform

from user_app.models import CustomUser

from django.contrib.auth import authenticate, login, logout

from django.core.mail import send_mail

from django.contrib.auth.hashers import make_password

import random


# register view
class RegisterView(View):

    def get(self,request):

        form = UserregisterForm

        return render(request,"register.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        CustomUser.objects.create_user(username= request.POST.get("username"),
                                       password= request.POST.get("password"),
                                       email= request.POST.get("email"),
                                       mobile_number = request.POST.get("mobile_number"))
        
            # mail = send_mail(subject="Hello from Dietlens!!!",
            #                  message="Welcome to Dietlens",
            #                  from_email="atiyanoushad@gmail.com",
            #                  recipient_list=[request.POST.get("email")],
            #                  fail_silently=True)
            
            # if mail:

            #     print("success")
        
        form = UserregisterForm

        return render(request,"register.html",{"form":form})
    
    # OR since we are using model form we can validate it and then use post function (because in model form we are not giving the field in custom manner, it is given in-built) i.e., by form.is_valid function. So either we can use the above way or we can use it in the way below that is 
    # by validation.
    
    # def post(self,request):
    # 
    #   print(request.POST)
    # 
    #   form = UserregisterForm(request.POST)
    #   
    #   if form.is_valid():
    # 
    #       print(form.cleaned_data)
    #       CustomUser.objects.create_user(username = form.cleaned_data.get("username"),
    #                                      email = form.clened_data.get("email"),
    #                                      mobile_number = form.cleaned_data.get("mobile_number"),
    #                                      password = form.cleaned_data.get("password"))
    # 
    #       return render(request,"signup.html")
    #   return render(request,"signup.html")  


# login view

class LoginView(View):

    def get(self,request):

        return render(request,"login.html")
    
    def post(self,request):

        username = request.POST.get("username")

        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:

            login(request,user)

            return redirect("register")
        
        return redirect("login")
    

# logout view

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("login")
    

class ForgotPasswordView(View):

    def get(self,request):

        form = Forgotemailform()

        return render(request,"forgot.html",{"form":form})
    
    def post(self,request):

        email = request.POST.get('email')

        user = CustomUser.objects.get(email = email)

        if user:

            otp_generate = random.randint(1000,9999)

            request.session['otp'] = otp_generate

            request.session['email'] = email

            send_mail(subject = "Forgot password",
                      message = str(otp_generate),
                      from_email = "atiyanoushad@gmail.com",
                      recipient_list = [email])

            print("done")

            return redirect("verify")   

        form = Forgotemailform() 
        
        return render(request,"forgot.html",{"form":form})
    

class OtpVerifyView(View):

    def get(self,request):

        form = OtpVerifyform()

        return render(request,"verify.html",{"form":form})
    
    def post(self,request):

        form = OtpVerifyform(request.POST)

        otp = request.POST.get("otp") 

        if request.session.get("otp") == int(otp):

            return redirect("reset")
        
        form = OtpVerifyform()

        return render(request,"verify.html",{"form":form})


class ResetPasswordView(View):

    def get(self,request):

        form = ResetPasswordform()

        return render(request,"reset.html",{"form":form})

    def post(self,request):

        new_password = request.POST.get("new_password")

        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:

            return render(request,"reset.html")
        
        email = request.session.get("email")

        user = CustomUser.objects.get(email = email)

        user.password = make_password(new_password)

        user.save()

        return redirect("login")

