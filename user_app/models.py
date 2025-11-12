from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

# User(AbstractUser) >> username, password, email, f_name, l_name, mobilenumber

# the below class CustomUser already contains the above field when we inherit AbstractUser class thus we only need to write the field that we need extra

class CustomUser(AbstractUser):

    mobile_number = models.CharField(max_length=12, unique=True)

    