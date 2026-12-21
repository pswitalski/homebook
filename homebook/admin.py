from django.contrib import admin

from .models import User, Household, Membership, Period, Expense, ShoppingItem


admin.site.register(User)
admin.site.register(Household)
admin.site.register(Membership)
admin.site.register(Period)
admin.site.register(Expense)
admin.site.register(ShoppingItem)
