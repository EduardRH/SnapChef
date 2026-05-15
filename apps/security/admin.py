from django.contrib import admin

from apps.security.models import Avatar, CustomUser, CustomUserManager

admin.site.register(CustomUser)
admin.site.register(Avatar)
