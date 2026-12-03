from django.db import models
from django.contrib.auth.models import AbstractUser

# AbstractUser by defult has filed of password,username,email and more...
class CustomUser(AbstractUser):
    age = models.PositiveIntegerField(null=True, blank=True)
    # age just accept number 10to more but int accept -10 to more
    