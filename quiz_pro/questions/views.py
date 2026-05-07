from django.shortcuts import render, get_object_or_404, redirect
from quizzes.models import Quiz
from results.models import Result
from accounts.models import Assignment


def quiz_take_view(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = quiz.get_questions()
    question_data = [(q, q.get_answers()) for q in questions]

    if request.method == 'POST':
        score = 0
        total = len(questions)
        breakdown = []

        for question in questions:
            selected_id = request.POST.get(f'question_{question.pk}')
            selected_text = None
            is_correct = False

            if selected_id:
                try:
                    selected = question.answer_set.get(pk=selected_id)
                    selected_text = selected.text
                    is_correct = selected.correct
                    if is_correct:
                        score += 1
                except Exception:
                    pass

            correct_answer = question.answer_set.filter(correct=True).first()

            breakdown.append({
                'question':       question.text,
                'your_answer':    selected_text or 'No answer',
                'correct_answer': correct_answer.text if correct_answer else '—',
                'is_correct':     is_correct,
            })

        percentage = round((score / total) * 100) if total > 0 else 0

        if request.user.is_authenticated:
            Result.objects.create(quiz=quiz, user=request.user, score=percentage)

            # Mark any matching assignments as completed
            Assignment.objects.filter(
                assigned_to=request.user,
                quiz=quiz,
                completed=False,
            ).update(completed=True, completed_score=percentage)

        # store breakdown in session so results page can read it
        request.session['quiz_breakdown'] = breakdown

        return redirect(f'/results/?quiz={pk}&score={percentage}&total={total}&got={score}')

    context = {
        'quiz': quiz,
        'question_data': question_data,
    }
    return render(request, 'questions/quiz_take.html', context)