document.addEventListener('DOMContentLoaded', () => {

    /* switching tabs */
    const tabs   = document.querySelectorAll('.profile-tab');
    const panels = document.querySelectorAll('.profile-tab-content');

    function openTab(target) {
        tabs.forEach(t => t.classList.remove('profile-tab--active'));
        const activeTab = document.querySelector(`.profile-tab[data-tab="${target}"]`);
        if (activeTab) activeTab.classList.add('profile-tab--active');
        panels.forEach(p => {
            p.style.display = p.id === `tab-${target}` ? 'block' : 'none';
        });
    }

    tabs.forEach(tab => {
        tab.addEventListener('click', () => openTab(tab.dataset.tab));
    });

    // Restore tab from URL param after redirect (e.g. ?tab=assignments)
    const urlTab = new URLSearchParams(window.location.search).get('tab');
    if (urlTab) openTab(urlTab);

    /* assign quiz dropdown */
    // Move all menus to <body> so nothing clips them
    document.querySelectorAll('.assign-dropdown-menu').forEach(menu => {
        document.body.appendChild(menu);
    });

    let activeMenu = null;

    function closeAllDropdowns() {
        document.querySelectorAll('.assign-dropdown-menu').forEach(m => {
            m.style.display = 'none';
        });
        activeMenu = null;
    }

    document.addEventListener('click', (e) => {
        const toggle = e.target.closest('.assign-dropdown-toggle');

        if (toggle) {
            e.stopPropagation();

            // Match toggle to its menu by index
            const allToggles = Array.from(document.querySelectorAll('.assign-dropdown-toggle'));
            const allMenus   = Array.from(document.querySelectorAll('.assign-dropdown-menu'));
            const idx        = allToggles.indexOf(toggle);
            const menu       = allMenus[idx];
            if (!menu) return;

            const isOpen = menu.style.display === 'block';
            closeAllDropdowns();
            if (isOpen) return;

            // Position the menu below the toggle button
            const btnRect = toggle.getBoundingClientRect();
            const scrollY = window.scrollY || window.pageYOffset;
            const scrollX = window.scrollX || window.pageXOffset;

            menu.style.position   = 'absolute';
            menu.style.visibility = 'hidden';
            menu.style.display    = 'block';
            menu.style.top        = '0px';
            menu.style.left       = '0px';

            const menuW = menu.offsetWidth;
            const top   = btnRect.bottom + scrollY + 6;
            const left  = btnRect.right  + scrollX - menuW;

            menu.style.top        = top  + 'px';
            menu.style.left       = left + 'px';
            menu.style.visibility = 'visible';
            activeMenu = menu;
            return;
        }

        if (!e.target.closest('.assign-dropdown-menu')) {
            closeAllDropdowns();
        }
    });

    window.addEventListener('scroll', closeAllDropdowns, true);
    window.addEventListener('resize', closeAllDropdowns);

});