from django.db import models

# Create your models here.

from user_app.models import CustomUser

class UserProfile(models.Model):

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    age = models.IntegerField()

    gender = models.CharField(max_length=30, choices = [('male','male'),
                                                        ('female','female')])
    
    height = models.FloatField()

    weight = models.FloatField()

    activity_field = models.CharField(max_length=100, choices=[('sedentary','sedentary'),
                                                               ('active','active'),
                                                               ('moderatively active','moderatively active'),
                                                               ('very active', 'very active')])
    
    goal = models.CharField(max_length=100, choices=[('lose weight','lose weight'),
                                                     ('gain weight', 'gain weight'),
                                                     ('maintain weight', 'maintain weight')])
    

    bmi = models.FloatField(null=True, blank=True)

    bmr = models.FloatField(null=True, blank=True)

    calories_needed = models.FloatField(null=True, blank=True)



class FoodLog(models.Model):

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    userprofile = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    food_name = models.CharField(max_length=100, blank=True, null=True)

    quantity = models.CharField(max_length=100, blank=True, null=True)

    calories_detected = models.CharField(max_length=100)

    food_image = models.ImageField(upload_to="food_images/")

    created_date = models.DateTimeField(auto_now_add=True)

    calories_status = models.CharField(max_length=100)   



# model 1 => to get which all users requested for payment
# model 2 => to get which all users succesfully completed payment


# model 1

class PremiumOrder(models.Model):

    #  forign key cause one user can make payment any num of times (subscribe and unsubscribe)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    order_id = models.CharField(max_length=30)

    amount = models.IntegerField()

    payment_id = models.CharField(max_length=50)

    signature = models.CharField(max_length=50)

    is_paid = models.BooleanField(default=False)

    created_At = models.DateTimeField(auto_now_add=True)

    