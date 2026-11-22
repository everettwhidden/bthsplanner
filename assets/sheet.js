// drag the add course bottom sheet down to close it (phones only).
// grab it anywhere except the search box. on the course list it only drags
// once the list is scrolled to the top, otherwise it just scrolls like normal
(() => {
    const PHONE = "(max-width: 600px)";
    const CLOSE_DISTANCE = 0.25;   // past a quarter of the sheet height
    const CLOSE_SPEED = 0.5;       // or a flick faster than this (px per ms)

    let sheet = null;
    let backdrop = null;
    let startY = 0;
    let samples = [];   // recent [time, y] points, for how fast the finger was going at the end
    let dy = 0;
    let dragging = false;
    let fromList = false;

    const reset = () => {
        sheet.style.transition = "";
        sheet.style.transform = "";
        if (backdrop) {
            backdrop.style.transition = "";
            backdrop.style.opacity = "";
        }
    };

    document.addEventListener("touchstart", (e) => {
        if (!matchMedia(PHONE).matches) return;
        sheet = e.target.closest(".library-panel.open");
        if (!sheet || e.target.closest("input")) return;

        const list = e.target.closest(".library-results");
        // list scrolled down, let it scroll instead
        if (list && list.scrollTop > 0) return;

        backdrop = document.querySelector(".library-backdrop");
        fromList = !!list;
        startY = e.touches[0].clientY;
        samples = [[performance.now(), startY]];
        dy = 0;
        dragging = true;
    }, { passive: true });

    document.addEventListener("touchmove", (e) => {
        if (!dragging) return;
        const now = performance.now();
        dy = e.touches[0].clientY - startY;
        samples.push([now, e.touches[0].clientY]);
        while (samples.length > 2 && now - samples[0][0] > 100) samples.shift();

        // on the list, a swipe up is a normal scroll, so hand it back
        if (fromList && dy < 0) {
            dragging = false;
            reset();
            return;
        }

        // past the top it only stretches a little, like ios
        const y = dy > 0 ? dy : dy / 4;
        sheet.style.transition = "none";
        sheet.style.transform = `translateY(${y}px)`;
        if (backdrop) {
            backdrop.style.transition = "none";
            backdrop.style.opacity = String(Math.max(0, 1 - y / sheet.offsetHeight));
        }
        e.preventDefault();   // stop the list from scrolling while dragging
    }, { passive: false });

    const end = () => {
        if (!dragging) return;
        dragging = false;

        // speed over the last ~100ms, so a slow drag that ends in a flick still counts
        const [t0, y0] = samples[0];
        const [t1, y1] = samples[samples.length - 1];
        const speed = t1 > t0 ? (y1 - y0) / (t1 - t0) : 0;
        const shouldClose = dy > sheet.offsetHeight * CLOSE_DISTANCE || (dy > 20 && speed > CLOSE_SPEED);

        // turn the css transition back on so it animates from where the finger left it
        sheet.style.transition = "";
        if (backdrop) backdrop.style.transition = "opacity 0.3s ease";

        if (!shouldClose) {
            reset();
            return;
        }

        // finish sliding down ourselves, then tell the app it's closed.
        // inline styles get cleared once it's offscreen
        const s = sheet;
        const b = backdrop;
        s.style.transform = "translateY(100%)";
        if (b) b.style.opacity = "0";
        document.getElementById("library-close")?.click();
        s.addEventListener("transitionend", () => {
            s.style.transform = "";
            if (b) {
                b.style.transition = "";
                b.style.opacity = "";
            }
        }, { once: true });
    };

    document.addEventListener("touchend", end);
    document.addEventListener("touchcancel", end);
})();
