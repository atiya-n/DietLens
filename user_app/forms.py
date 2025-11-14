from django import forms

from user_app.models import CustomUser

class UserregisterForm(forms.ModelForm):

    class Meta:

        model = CustomUser

        fields = ["username", "password", "email", "mobile_number"]

        # widgets is a dictionary while fields is a list
        widgets = {

            "username":forms.TextInput(attrs={
                
                "class" : "form-control",
                "placeholder" : "Enter username"
            }),

            "password":forms.PasswordInput(attrs={

                "class" : "form-control",
                "placeholder" : "Enter password"
            }),

            "email":forms.EmailInput(attrs={

                "class" : "form-control",
                "placeholder" : "Enter email"
            }),

            "mobile_number":forms.TextInput(attrs={

                "class" : "form-control",
                "placeholder" : "Enter number"
            }),


        }



class Forgotemailform(forms.Form):

    email = forms.CharField(max_length=30)


class OtpVerifyform(forms.Form):

    otp = forms.CharField(max_length=10)


class ResetPasswordform(forms.Form):

    new_password = forms.CharField(max_length=20)

    confirm_password = forms.CharField(max_length=20)



