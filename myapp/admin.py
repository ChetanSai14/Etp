from django.contrib import admin
from .models import Order, Reservation

admin.site.register(Order)
admin.site.register(Reservation)