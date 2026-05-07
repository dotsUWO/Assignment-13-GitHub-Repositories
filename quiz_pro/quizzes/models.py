from django.db import models

#subject options - add history? look into other subs
DIFF_CHOICES = (
    ('math', 'math'),
    ('English', 'English'),
    ('Science', 'Science'),
    ('Social Studies', 'Social Studies'),
    ('Other', 'Other'),
)

class Quiz(models.Model):
    name = models.CharField(max_length=150)
    subject = models.CharField(max_length=50, choices=DIFF_CHOICES, default='math')
    topic = models.CharField(max_length=150)
    num_of_questions = models.IntegerField()
    time = models.IntegerField(help_text='duration of the quiz in minutes')

    def __str__(self):
        return f"{self.name} - {self.topic}"

    def get_questions(self):
        return self.question_set.all()[:self.num_of_questions]

#plural - DOES NOT WORK!!!
    class Meta:
        verbose_name_plural = 'Quizzes'