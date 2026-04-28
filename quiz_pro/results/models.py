from django.utils import timezone
from django.contrib.auth.models import User
from django.db import models
from django.contrib.auth.models import User
from quizzes.models import Quiz

class Result(models.Model):
    #result to quiz // deleted if the quiz is deleted
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    #result to user // deleted if the user is deleted
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.FloatField(default=0)
    created = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return str(self.pk)