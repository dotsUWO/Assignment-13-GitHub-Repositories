from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from quizzes.models import Quiz


class Result(models.Model):
    quiz    = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    user    = models.ForeignKey(User, on_delete=models.CASCADE)
    score   = models.FloatField(default=0)
    created = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} — {self.quiz.name}: {self.score}%"