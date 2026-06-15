from django.db import models
from subjects.models import Subject


class Flashcard(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    answer = models.TextField()

    interval = models.IntegerField(
        default=1
    )

    repetition = models.IntegerField(
        default=0
    )

    ease_factor = models.FloatField(
        default=2.5
    )

    next_review = models.DateField()

    def __str__(self):
        return self.question