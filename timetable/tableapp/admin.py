from django.contrib import admin
from .models import BaseModel,Course

# Register your models here.
admin.site.register(BaseModel)
admin.site.register(Course)