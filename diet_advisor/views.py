from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View, CreateView, UpdateView

from diet_advisor.forms import UserProfileForm, food_upload_form

from diet_advisor.models import UserProfile, FoodLog, PremiumOrder

from django.urls import reverse_lazy

from twilio.rest import Client

from django.conf import settings

from django.shortcuts import get_object_or_404

from django.urls import reverse_lazy

import google.generativeai as genai

import json

import razorpay



class UserProfileCreateView(CreateView):

    model = UserProfile

    form_class = UserProfileForm

    template_name = "create_profile.html"

    success_url = reverse_lazy("home")

    def form_valid(self, form):

        profile = form.save(commit=False)

        profile.user = self.request.user

        # bmi calculation    (weight in kg and height in metre)
        height = profile.height/100

        bmi = profile.weight/(height**2)

        # bmr calculation
        if profile.gender == "male":

            bmr = 10 * profile.weight + 6.25 * profile.height - 5 * profile.age + 5

        else:   # if female

            bmr = 10 * profile.weight + 6.25 * profile.height - 5 * profile.age - 161

        # activity field calculation

        if bmi < 18.5:

            activity_field = 'sedentary'

            factor = 1.2

        elif bmi < 25:

            activity_field = 'active'

            factor = 1.37

        elif bmi < 30:

            activity_field = 'moderatively active'

            factor = 1.55

        else:

            activity_field = 'very active'

            factor = 1.72

            
        profile.activity_field = activity_field

        # calorie calculation

        calories_required = bmr * factor

        if profile.goal == "lose weight":
        
            target_calories = calories_required - 400

        elif profile.goal == "gain weight":

            target_calories = calories_required + 400

        else:

            target_calories = calories_required

        profile.bmi = bmi

        profile.bmr = bmr

        profile.calories_needed = target_calories

        profile.save()

        message = f""" 
                       Hello {profile.user.username}, 
                       BMI {profile.bmi},
                       BMR {profile.bmr}

                   """
        
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

        message = client.messages.create(
            from_='whatsapp:+14155238886',
            body = message ,
            # content_sid='HXb5b62575e6e4ff6129ad7c8efe1f983e',
            to='whatsapp:+919072734569'
        )

        print(message.sid)

        return super().form_valid(form)




# update view

class UserProfileUpdateView(UpdateView):

    model = UserProfile

    form_class = UserProfileForm

    template_name = "update_profile.html"

    success_url = reverse_lazy("home")

    def get_queryset(self):

        return UserProfile.objects.filter(user = self.request.user)


# delete view 

class UserProfileDeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        delete_profile = get_object_or_404(UserProfile, id = id, user = request.user)

        delete_profile.delete()

        return redirect("home")
    

# details list view

class UserProfileListView(View):

    def get(self,request):

        list_profile = UserProfile.objects.get(user = request.user)

        return render(request,"list_profile.html",{"list_profile":list_profile})

    

# picture form

class FoodUploadView(CreateView):

    model = FoodLog

    form_class = food_upload_form

    template_name = "food_upload.html"

    # success_url = reverse_lazy("result")

    def form_valid(self, form ):

        food = form.save(commit=False)

        food.user = self.request.user

        food.userprofile = UserProfile.objects.get(user = self.request.user)

        food_image = self.request.FILES.get("food_image")

        genai.configure(api_key = "AIzaSyBY1L1aDP0d64TA5xXHhsOaOIHI8KjDL0s")

        image_bytes = food_image.read()

        model = genai.GenerativeModel("gemini-2.5-flash",
                                      generation_config={"response_mime_type":"application/json"} )

        prompt = """
                 Identify this food item and return response strictly and only in this json format
                 {
                    "food_name":"",
                    "quantity":"",
                    "calories":"",
                 }

                 """
        
        response = model.generate_content([prompt, {"mime_type":food_image.content_type, "data":image_bytes}])

        result = response.text

        data = json.loads(result)

        food.food_name = data['food_name']

        food.quantity = data['quantity']

        food.calories_detected = data['calories']

        print(data)

        food.save()

        return redirect("result", pk = food.id)
    


# food result view

class FoodResultView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        food = FoodLog.objects.get(id = id)

        return render(request,"result_page.html",{"food":food})
    

# premium clicking view
class CreatePremiumView(View):

    template_name = 'premium_pay.html'

    def get(self,request):

        amount = 10000      # since its in paisa form for 100rs we have to write 10000 paisa

        client = razorpay.Client(auth = (settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))

        razorpay_order = client.order.create({ 'amount':amount,
                                              'currency':'INR' })
        
        order_id = razorpay_order["id"]
        
        # print(order_id)

        order = PremiumOrder.objects.create(user = request.user,
                                            order_id = order_id,
                                            amount = amount)

        return render(request, "payment.html", {"order":order, 
                                                "amount":amount, 
                                                "key_id":settings.RAZOR_KEY_ID})
    


class PaymentSuccessView(View):

    def post(self,request):

        payment_id = request.POST.get("razorpay_payment_id")

        order_id = request.POST.GET("razorpay_order_id")

        signature = request.POST.get("razorpay_signature")

        order = PremiumOrder.objects.get(order_id = order_id)

        order.payment_id = payment_id

        order.signature = signature

        order.is_paid = True

        order.save()

        return redirect("home")
    


