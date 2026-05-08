//stop audio from restarting after selecting avatar
const audio = document.getElementById('bg-audio');

// Restore playback position from before the last form submit
const savedTime = sessionStorage.getItem('avatarAudioTime');
if (savedTime) {
    audio.addEventListener('canplay', () => {
        audio.currentTime = parseFloat(savedTime);
        sessionStorage.removeItem('avatarAudioTime');
    }, { once: true });
}

// Save position just before the page unloads (form submit triggers this)
window.addEventListener('beforeunload', () => {
    sessionStorage.setItem('avatarAudioTime', audio.currentTime);
});