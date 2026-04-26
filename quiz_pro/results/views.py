from django.shortcuts import render, get_object_or_404
from quizzes.models import Quiz

def results_view(request):
    #score details
    quiz_pk = request.GET.get('quiz')
    score = request.GET.get('score', 0)  # percentage
    total = request.GET.get('total', 0)
    got = request.GET.get('got', 0)

    quiz = get_object_or_404(Quiz, pk=quiz_pk) if quiz_pk else None

    context = {
        'quiz': quiz,
        'score': int(score),
        'total': int(total),
        'got': int(got),
    }
    return render(request, 'results/results.html', context)