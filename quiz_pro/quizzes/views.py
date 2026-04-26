from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from .models import Quiz


class QuizListView(ListView):
    model = Quiz
    template_name = 'quizzes/main.html'
    context_object_name = 'object_list'

    def get_queryset(self):
        qs = super().get_queryset()
        subject = self.request.GET.get('subject')
        if subject:
            qs = qs.filter(subject=subject)
        return qs


def quiz_detail_view(request, pk):
    #fetch quiz by primary key else 404
    quiz = get_object_or_404(Quiz, pk=pk)
    return render(request, 'quizzes/quiz_detail.html', {'obj': quiz})