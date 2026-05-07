from django.db import models

SUBJECT_CHOICES = [
    ('Math',          'Math'),
    ('English',       'English'),
    ('Science',       'Science'),
    ('Social Studies','Social Studies'),
    ('Other',         'Other'),
]


class Quiz(models.Model):
    name             = models.CharField(max_length=150)
    subject          = models.CharField(max_length=50, choices=SUBJECT_CHOICES, default='Math')
    topic            = models.CharField(max_length=150)
    num_of_questions = models.IntegerField()
    time             = models.IntegerField(help_text='Duration of the quiz in minutes')

    class Meta:
        verbose_name_plural = 'Quizzes'

    def __str__(self):
        return f"{self.name} - {self.topic}"

    def get_questions(self):
        return self.question_set.all()[:self.num_of_questions]