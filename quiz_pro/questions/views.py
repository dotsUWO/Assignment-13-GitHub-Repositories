from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from quizzes.models import Quiz
from results.models import Result

#fetch quiz else 404
def quiz_take_view(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = quiz.get_questions()

    #question to answers
    question_data = [(q, q.get_answers()) for q in questions]

    if request.method == 'POST':
        score = 0
        total = len(questions)
        #review answers
        for question in questions:
            selected_id = request.POST.get(f'question_{question.pk}')
            if selected_id:
                try:
                    answer = question.answer_set.get(pk=selected_id)
                    if answer.correct:
                        score += 1
                except Exception:
                    pass
        #grade
        percentage = round((score / total) * 100) if total > 0 else 0
        #save results
        if request.user.is_authenticated:
            Result.objects.create(
                quiz=quiz,
                user=request.user,
                score=percentage,
            )
        return redirect(f'/results/?quiz={pk}&score={percentage}&total={total}&got={score}')

    context = {
        'quiz': quiz,
        'question_data': question_data,
    }
    return render(request, 'questions/quiz_take.html', context)