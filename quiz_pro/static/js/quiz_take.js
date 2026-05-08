document.addEventListener('DOMContentLoaded', () => {

    const totalQuestions = window.QUIZ_TOTAL_QUESTIONS;
    const totalSeconds   = window.QUIZ_TIME_MINUTES * 60;

    let current     = 1;
    let secondsLeft = totalSeconds;

    /* countdown timer */
    const display = document.getElementById('time-display');
    const timerEl = document.getElementById('timer');

    const interval = setInterval(() => {
        secondsLeft--;
        const m = Math.floor(secondsLeft / 60).toString().padStart(2, '0');
        const s = (secondsLeft % 60).toString().padStart(2, '0');
        display.textContent = `${m}:${s}`;
        if (secondsLeft <= 60) timerEl.classList.add('warning');
        if (secondsLeft <= 0) {
            clearInterval(interval);
            document.getElementById('quiz-form').submit();
        }
    }, 1000);

    /* question nav */
    function showQuestion(n) {
        document.querySelectorAll('.question-card').forEach(c => c.style.display = 'none');
        document.getElementById(`q-card-${n}`).style.display = 'block';

        document.getElementById('btn-prev').style.display   = n > 1              ? 'inline-flex' : 'none';
        document.getElementById('btn-next').style.display   = n < totalQuestions ? 'inline-flex' : 'none';
        document.getElementById('btn-submit').style.display = n === totalQuestions ? 'inline-flex' : 'none';

        // Update progress bar
        const pct = ((n - 1) / totalQuestions) * 100;
        document.getElementById('progress-bar').style.width = pct + '%';
    }

    window.changeQuestion = function (dir) {
        current = Math.min(Math.max(current + dir, 1), totalQuestions);
        showQuestion(current);
    };

    /* answer selection */
    window.selectAnswer = function (input, questionPk) {
        // Remove selected from all options for this question
        document.querySelectorAll(`label[id^="label-${questionPk}-"]`)
            .forEach(l => l.classList.remove('selected'));
        // Highlight the chosen option
        input.closest('label').classList.add('selected');
    };

});