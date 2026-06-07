from django import forms

from diet_advisor.models import UserProfile,FoodLog

class UserProfileForm(forms.ModelForm):

    class Meta:

        model = UserProfile

        fields = ['age','gender','height','weight','goal']


class food_upload_form(forms.ModelForm):

    class Meta:

        model = FoodLog

        fields = ["food_image"]




