from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=50)
    email_Id=models.EmailField(max_length=200)
    phone_no=models.CharField(max_length=10)
    message=models.TextField(default='',blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return f'{self.name} {self.postdate}'

