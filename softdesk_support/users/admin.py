from django.contrib import admin

from users.models import User


class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "id", "first_name", "last_name")


admin.site.register(User, UserAdmin)
