from django.db import models


class Student(models.Model):

    reference_number = models.CharField(
        max_length=20,
        unique=True
    )

    full_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    department = models.CharField(max_length=100)

    year_of_study = models.IntegerField()

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    gender = models.CharField(max_length=20)

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
