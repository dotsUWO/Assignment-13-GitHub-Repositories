from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView

from .models import Quiz


class QuizListView(ListView):
    model                = Quiz
    template_name        = 'quizzes/main.html'
    context_object_name  = 'object_list'

    def get_queryset(self):
        qs      = super().get_queryset()
        subject = self.request.GET.get('subject')
        return qs.filter(subject=subject) if subject else qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user    = self.request.user
        context['current_avatar'] = user.profile.avatar if user.is_authenticated else 'Ditto.png'
        return context


def quiz_detail_view(request, pk):
    return render(request, 'quizzes/quiz_detail.html', {'obj': get_object_or_404(Quiz, pk=pk)})