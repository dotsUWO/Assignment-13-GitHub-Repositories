from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from quizzes.models import Quiz
from results.models import Result
from accounts.models import Assignment

def quiz_take_view(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = list(quiz.get_questions().prefetch_related('answer_set'))

    if request.method == 'POST':
        score = 0
        breakdown = []

        for question in questions:
            #map answer PKs to Answer objects for lookup
            answers_map = {str(a.pk): a for a in question.answer_set.all()}
            selected = answers_map.get(request.POST.get(f'question_{question.pk}', ''))
            is_correct = bool(selected and selected.correct)
            correct_ans = next((a for a in answers_map.values() if a.correct), None)

            if is_correct:
                score += 1

            #per-question result breakdown
            breakdown.append({
                'question': question.text,
                'your_answer': selected.text if selected else 'No answer',
                'correct_answer': correct_ans.text if correct_ans else '-',
                'is_correct': is_correct,
            })

        total = len(breakdown)
        percentage = round((score / total) * 100) if total else 0

        if request.user.is_authenticated:
            Result.objects.create(quiz=quiz, user=request.user, score=percentage)
            Assignment.objects.filter(assigned_to=request.user, quiz=quiz, completed=False).update(completed=True, completed_score=percentage)

        #display breakdown for the quiz
        request.session['quiz_breakdown'] = breakdown
        url = reverse('results:results') + f'?quiz={pk}&score={percentage}&total={total}&got={score}'

        return redirect(url)
    #render the quiz form
    question_data = [(q, q.answer_set.all()) for q in questions]
    return render(request, 'questions/quiz_take.html', {'quiz': quiz, 'question_data': question_data})