from django.db import models

class UserDetail(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.CharField(max_length=50)  # store combined month/day/year
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
