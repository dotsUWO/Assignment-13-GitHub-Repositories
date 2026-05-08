document.addEventListener('DOMContentLoaded', () => {

    const finalScore    = window.QUIZ_FINAL_SCORE;
    const circumference = 314;
    const arc           = document.getElementById('score-arc');
    const text          = document.getElementById('score-text');
    let current         = 0;

    /* animated score ring */
    const anim = setInterval(() => {
        current = Math.min(current + 2, finalScore);
        text.textContent           = current + '%';
        arc.style.strokeDashoffset = circumference - (current / 100) * circumference;
        if (current >= finalScore) clearInterval(anim);
    }, 20);

    /* result audio */
    const audioFile =
        finalScore >= 100 ? '/static/audio/success.mp3' :
        finalScore >  50  ? '/static/audio/passed.mp3'  :
                            '/static/audio/failed.mp3';
    new Audio(audioFile).play();

    /* confetti on 100 */
    if (finalScore >= 100) {
        confetti({ particleCount: 300, spread: 90, origin: { x: 1, y: 0.9 } });
        confetti({ particleCount: 300, spread: 90, origin: { x: 0, y: 0.9 } });
    }

});