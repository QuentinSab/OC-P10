from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import date


class User(AbstractUser):
    birth_date = models.DateField(null=True, blank=True)
    can_be_contacted = models.BooleanField(default=False)
    can_data_be_shared = models.BooleanField(default=False)

    def age(self):
        # Calculate age from birth date
        if self.birth_date:
            today = date.today()

            years_difference = today.year - self.birth_date.year
            has_had_birthday = (
                today.month > self.birth_date.month
                or (today.month == self.birth_date.month and today.day >= self.birth_date.day)
            )
            if has_had_birthday:
                return years_difference
            else:
                return years_difference - 1

        return None

    def __str__(self):
        return self.username
