import secrets
import string
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=150)


def generate_invite_code():
    invite_code = "".join(secrets.choice(string.digits + string.ascii_uppercase) for i in range(8))
    return invite_code


class Household(models.Model):
    class Currency(models.TextChoices):
        PLN = "PLN", "PLN (Polish Zloty)"
        EUR = "EUR", "EUR (Euro)"
        USD = "USD", "USD (US Dollar)"


    name = models.CharField(max_length=100)
    currency = models.CharField(max_length=3, choices=Currency.choices, default=Currency.PLN)
    invite_code = models.CharField(max_length=8, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def save(self, *args, **kwargs):
        if not self.invite_code:
            while True:
                new_invite_code = generate_invite_code()

                if not Household.objects.filter(invite_code = new_invite_code).exists():
                    self.invite_code = new_invite_code
                    break

        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.name} {self.invite_code}"


class Membership(models.Model):
    class Role(models.TextChoices):
        OWNER = 'owner', 'Owner'
        MEMBER = 'member', 'Member'


    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="membership")
    household = models.ForeignKey(Household, on_delete=models.CASCADE, related_name="memberships")
    role = models.CharField(choices=Role.choices, default=Role.MEMBER, max_length=6)
    joined_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.user.email} {self.household.name}"


class Period(models.Model):
    household = models.ForeignKey(Household, on_delete=models.CASCADE, related_name="periods")
    started_at = models.DateTimeField(auto_now_add=True)
    closed_at = models.DateTimeField(blank=True, null=True)
    is_closed = models.BooleanField(default=False)

    def __str__(self) -> str:
        status = "Closed" if self.is_closed else "Open"
        return f"{self.household.name} - {self.started_at:%Y-%m-%d} ({status})"


class Category(models.TextChoices):
    SHOPPING = "shopping", "Shopping"
    BILLS = "bills", "Bills"
    TRIPS = "trips", "Trips"
    OTHER = "other", "Other"


class Expense(models.Model):
    title = models.CharField(max_length=150)
    amount_cents = models.PositiveIntegerField()
    period = models.ForeignKey(Period, on_delete=models.CASCADE, related_name="expenses")
    paid_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name="paid_expenses")
    category = models.CharField(choices=Category.choices, default=Category.SHOPPING, max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.title} - {self.amount_cents / 100:.2f} ({self.paid_by.first_name})"


class ShoppingItem(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(choices=Category.choices, default=Category.SHOPPING, max_length=8)
    quantity = models.CharField(max_length=50, blank=True)
    household = models.ForeignKey(Household, on_delete=models.CASCADE, related_name="shopping_items")
    is_bought = models.BooleanField(default=False)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="added_items")
    bought_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="bought_items")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.name} - ({'Bought' if self.is_bought else 'To buy'})"