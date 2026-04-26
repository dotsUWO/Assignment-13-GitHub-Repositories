from django.db import models
from quizzes.models import Quiz

class Question(models.Model):
    text = models.CharField(max_length=200)
    #each question belongs to a quiz // deleted with it
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    #timstamp
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.text)

    def get_answers(self):
        return self.answer_set.all()
        #return self.quiz.answers.all()

class Answer(models.Model):
    text = models.CharField(max_length=200)
    correct = models.BooleanField(default=False)
    #each answer belongs to a question // deleted with it
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    #timstamp
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"question: {(self.question.text)}, answer: {(self.text)}, correct: {self.correct}"