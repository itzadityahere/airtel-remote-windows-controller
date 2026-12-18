(() => {
    if (window.airtelNavigationLoaded) return;
    window.airtelNavigationLoaded = true;

    const selector = [
        'a[href]',
        'button',
        '[role="button"]',
        '[role="link"]',
        '[tabindex]:not([tabindex="-1"])',
        'ytd-rich-item-renderer',
        'ytd-compact-video-renderer',
        'ytd-video-renderer'
    ].join(',');

    function visibleElements() {
        return [...document.querySelectorAll(selector)].filter(el => {
            const r = el.getBoundingClientRect();
            const s = getComputedStyle(el);
            return r.width > 40 && r.height > 30 &&
                r.bottom > 0 && r.top < innerHeight &&
                r.right > 0 && r.left < innerWidth &&
                s.visibility !== 'hidden' &&
                s.display !== 'none';
        });
    }

    function navigate(direction) {
        const elements = visibleElements();
        if (!elements.length) return;

        const current = document.activeElement;
        const currentRect = current?.getBoundingClientRect();
        let origin;

        if (currentRect && current !== document.body &&
            currentRect.width && currentRect.height) {
            origin = {
                x: currentRect.left + currentRect.width / 2,
                y: currentRect.top + currentRect.height / 2
            };
        } else {
            origin = { x: innerWidth / 2, y: innerHeight / 2 };
        }

        let best = null;
        let bestScore = Infinity;

        for (const el of elements) {
            if (el === current || el.contains(current)) continue;

            const r = el.getBoundingClientRect();
            const x = r.left + r.width / 2;
            const y = r.top + r.height / 2;

            const dx = x - origin.x;
            const dy = y - origin.y;

            let primary, secondary;

            if (direction === 'right') {
                if (dx <= 5) continue;
                primary = dx;
                secondary = Math.abs(dy);
            } else if (direction === 'left') {
                if (dx >= -5) continue;
                primary = -dx;
                secondary = Math.abs(dy);
            } else if (direction === 'down') {
                if (dy <= 5) continue;
                primary = dy;
                secondary = Math.abs(dx);
            } else {
                if (dy >= -5) continue;
                primary = -dy;
                secondary = Math.abs(dx);
            }

            const score = primary + secondary * 1.5;

            if (score < bestScore) {
                bestScore = score;
                best = el;
            }
        }

        if (best) {
            best.setAttribute('tabindex', '0');
            best.focus({ preventScroll: true });
            best.scrollIntoView({
                behavior: 'smooth',
                block: 'nearest',
                inline: 'nearest'
            });
        } else {
            window.scrollBy({
                top: direction === 'down' ? 350 :
                     direction === 'up' ? -350 : 0,
                left: direction === 'right' ? 350 :
                      direction === 'left' ? -350 : 0,
                behavior: 'smooth'
            });
        }
    }

    document.addEventListener('keydown', event => {
        const directions = {
            ArrowUp: 'up',
            ArrowDown: 'down',
            ArrowLeft: 'left',
            ArrowRight: 'right'
        };

        if (directions[event.key]) {
            event.preventDefault();
            event.stopImmediatePropagation();
            navigate(directions[event.key]);
        }
    }, true);

    console.log('[Airtel TV Navigation] Ready');
})();
