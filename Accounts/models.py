from django.db import models
from django.contrib.auth.models import AbstractUser


class CreateUser(AbstractUser):
    phone_number = models.CharField(max_length=15, null=True)
    avatar = models.ImageField(upload_to='media', null=True, blank=True)
    telegram_registered = models.BooleanField(default=False)
    chat_id = models.IntegerField(null=True, blank=True)