from django import forms

from user_app.models import CustomUser

class UserregisterForm(forms.ModelForm):

    class Meta:

        model = CustomUser

        fields = ["username", "password", "email", "mobile_number"]



class Forgotemailform(forms.Form):

    email = forms.CharField(max_length=30)


class OtpVerifyform(forms.Form):

    otp = forms.CharField(max_length=10)
    

class ResetPasswordform(forms.Form):

    new_password = forms.CharField(max_length=20)

    confirm_password = forms.CharField(max_length=20)

    

