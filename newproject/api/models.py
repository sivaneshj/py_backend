from django.db import models

class mall_users(models.Model):
    userName = models.CharField(max_length=30)
    password = models.CharField(max_length=20)
    role = models.CharField(max_length=10)
    def __str__(self):
        return self.userName
