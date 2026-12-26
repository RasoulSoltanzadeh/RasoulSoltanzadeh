from django.contrib import admin
from .models import User, Car, MemberCarRelationship

# Register your models here.
admin.site.register(Car)
admin.site.register(MemberCarRelationship)