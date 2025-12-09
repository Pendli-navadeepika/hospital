from django.contrib import admin

# Register your models here.
from .models import doctor
admin.site.register(doctor)
from .models import patient
admin.site.register(patient)