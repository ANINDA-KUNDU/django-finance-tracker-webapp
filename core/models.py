from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField( User, on_delete = models.CASCADE )
    income = models.DecimalField( default = 0, max_digits = 40, decimal_places = 2 )
    expense = models.DecimalField( default = 0, max_digits = 40, decimal_places = 2 )
    balance = models.DecimalField( default = 0, max_digits = 40, decimal_places = 2 )
    
    def __str__(self):
        return self.user.username

class Expense(models.Model):
    TYPE = (
        ('Positive', 'POSITIVE'),
        ('Negetive', 'NEGETIVE'),
    )
    user = models.ForeignKey( User, on_delete = models.CASCADE )
    name = models.CharField( max_length = 255 )
    amount = models.DecimalField( default = 0, max_digits = 40, decimal_places = 2 )
    expense_type = models.CharField( max_length = 255, choices = TYPE, default = 'POSITIVE' )
    
    def __str__(self):
        return self.name