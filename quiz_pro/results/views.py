from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from quizzes.models import Quiz
from .models import Result


def results_view(request):
    quiz_pk = request.GET.get('quiz')
    context = {
        'quiz':      get_object_or_404(Quiz, pk=quiz_pk) if quiz_pk else None,
        'score':     int(request.GET.get('score', 0)),
        'total':     int(request.GET.get('total', 0)),
        'got':       int(request.GET.get('got', 0)),
        'breakdown': request.session.pop('quiz_breakdown', []),
    }
    return render(request, 'results/results.html', context)


@login_required
def scores_view(request):
    results = Result.objects.filter(user=request.user).select_related('quiz').order_by('quiz__name', '-id')
    return render(request, 'results/scores.html', {'results': results})