from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Department, Designation, Role, Permission

admin.site.register(Department)
admin.site.register(Designation)
admin.site.register(Role)
admin.site.register(Permission)