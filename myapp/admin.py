from django.contrib import admin
from .models import Forms





@admin.register(Forms)
class FormAdmin(admin.ModelAdmin):
    list_display=('name','age','dob')
# Register your models here.
