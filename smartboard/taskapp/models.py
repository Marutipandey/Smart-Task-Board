from django.db import models
from django.utils import timezone
from datetime import timedelta
import random


class Task(models.Model):

    PRIORITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    )

    title = models.CharField(max_length=200)

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES
    )

    estimated_time = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    completed = models.BooleanField(default=False)

    locked_until = models.DateTimeField(
        null=True,
        blank=True
    )

    def is_locked(self):

        if self.locked_until:
            return timezone.now() < self.locked_until

        return False

    def hidden_logic(self):

        random_number = random.randint(1, 5)

        if random_number == 3:
            return False

        return True

    def __str__(self):
        return self.title