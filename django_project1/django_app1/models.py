from django.db import models
from django import forms
from django.contrib.auth.models import User

# Create your models here.
class Car(models.Model):
    name = models.CharField(max_length=128)
    year = models.IntegerField()
    km_driven = models.FloatField()
    fuel = models.CharField(max_length=32, choices={'Petrol':'Petrol', 'Diesel':'Diesel', 'CNG':'CNG', 'LPG':'LPG'})
    seller_type = models.CharField(max_length=32, choices={'Individual':'Individual', 'Dealer':'Dealer', 'Trustmark Dealer':'Trustmark Dealer'})
    transmission = models.CharField(max_length=32, choices={'Manual':'Manual', 'Automatic':'Automatic'})
    owner = models.CharField(max_length=32, choices={'First Owner' : 'First Owner', 'Second Owner' : 'Second Owner', 'Third Owner' : 'Third Owner', 'Fourth & Above Owner' : 'Fourth & Above Owner', 'Test Drive Car' : 'Test Drive Car'})
    mileage = models.FloatField()
    engine = models.FloatField()
    max_power = models.FloatField()
    seats = models.IntegerField()
    members = models.ManyToManyField(User, symmetrical=False, through='MemberCarRelationship', through_fields=('car', 'user'), related_name='cars')
    
    def __str__(self): 
        return f"name: {self.name} year: {self.year} km_driven: {self.km_driven} fuel: {self.fuel} seller_type: {self.seller_type} transmission: {self.transmission} owner: {self.owner} mileage: {self.mileage} engine: {self.engine} max_power: {self.max_power} seats: {self.seats} members: ({self.members.__str__()})"

############################################################################################################################################
class MemberCarRelationship(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_car_relationships')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='car_user_relationships')
    role = models.CharField(max_length=32, blank=True)
    
    def __str__(self):
        return f"user: {self.user.username} car: {self.house.name} role: {self.role}"