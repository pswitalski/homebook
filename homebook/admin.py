from django.contrib import admin

from .models import User, Household, Membership, Period


admin.site.register(User)
admin.site.register(Household)
admin.site.register(Membership)
admin.site.register(Period)
