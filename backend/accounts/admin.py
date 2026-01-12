from django.contrib import admin
from .models import User, ParentProfile, ChildProfile

admin.site.register(User)
admin.site.register(ParentProfile)
admin.site.register(ChildProfile)
