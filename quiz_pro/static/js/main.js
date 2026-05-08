document.addEventListener('DOMContentLoaded', () => {

    /* navbar hamburger toggle */
    const navbar    = document.getElementById('navbar');
    const navToggle = document.getElementById('navToggle');

    if (navbar && navToggle) {
        navToggle.addEventListener('click', () => {
            const open = navbar.classList.toggle('navbar--open');
            navToggle.setAttribute('aria-expanded', open);
        });

        // Close the mobile menu when any nav link is clicked
        navbar.querySelectorAll('.navbar-links a').forEach(link => {
            link.addEventListener('click', () => {
                navbar.classList.remove('navbar--open');
                navToggle.setAttribute('aria-expanded', 'false');
            });
        });
    }

    /* profile dropdown */
    const profileToggle = document.getElementById('profileToggle');
    const profileMenu   = document.getElementById('profileMenu');

    if (profileToggle && profileMenu) {
        profileToggle.addEventListener('click', (e) => {
            e.stopPropagation();
            const open = profileMenu.classList.toggle('nav-dropdown-menu--open');
            profileToggle.setAttribute('aria-expanded', open);

            if (open) {
                const btnRect = profileToggle.getBoundingClientRect();
                profileMenu.style.top  = (btnRect.bottom + 8) + 'px';
                const menuW   = profileMenu.offsetWidth;
                const centreX = btnRect.left + btnRect.width / 2;
                profileMenu.style.left = Math.max(8, centreX - menuW / 2) + 'px';
            }
        });

        // Close on outside click
        document.addEventListener('click', () => {
            profileMenu.classList.remove('nav-dropdown-menu--open');
            profileToggle.setAttribute('aria-expanded', 'false');
        });

        // Close when a menu item is clicked
        profileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                profileMenu.classList.remove('nav-dropdown-menu--open');
                profileToggle.setAttribute('aria-expanded', 'false');
            });
        });
    }

});