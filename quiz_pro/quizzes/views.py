from django.shortcuts import render
from .models import Quiz
from django.views.generic import ListView

class QuizListView(ListView):
    model = Quiz
    template_name = 'quizzes/main.html'

def quiz_view(request, pk):
    quiz = Quiz.objects.filter(pk=pk)
    return render(request, 'quizzes/quiz.html', {'obj': quiz})