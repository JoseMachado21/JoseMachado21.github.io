const root = document.documentElement;
const themeButton = document.querySelector("#theme");
const languageLink = document.querySelector(".language");
const themeColor = document.querySelector('meta[name="theme-color"]');

function refreshTheme() {
    const isDark = root.dataset.theme === "dark";
    themeButton.textContent = isDark ? themeButton.dataset.light : themeButton.dataset.dark;
    themeColor.content = isDark ? "#080d1e" : "#f5f8ff";
}

themeButton.hidden = false;
refreshTheme();
themeButton.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    try {
        localStorage.setItem("portfolio-theme", root.dataset.theme);
    } catch {
        // Changing the current page's theme does not require persistent storage.
    }
    refreshTheme();
});

const otherPage = languageLink.href;
function syncLanguageLink() {
    languageLink.href = otherPage + location.hash;
}
syncLanguageLink();
window.addEventListener("hashchange", syncLanguageLink);

const surface = document.querySelector("#particles-canvas");
const context = surface.getContext("2d");
if (context) startParticles();

function startParticles() {
    const reduced = matchMedia("(prefers-reduced-motion: reduce)");
    const small = matchMedia("(max-width: 650px)");
    const pointer = { x: -1000, y: -1000 };
    let particles = [];
    let width = 0;
    let height = 0;
    let frame = 0;
    let previous = 0;

    function resize() {
        width = surface.clientWidth;
        height = surface.clientHeight;
        const ratio = Math.min(window.devicePixelRatio || 1, 1.5);
        surface.width = width * ratio;
        surface.height = height * ratio;
        context.setTransform(ratio, 0, 0, ratio, 0, 0);
        const count = Math.min(42, Math.floor(width * height / 20000));
        particles = Array.from({ length: count }, () => ({
            x: Math.random() * width, y: Math.random() * height,
            dx: (Math.random() - .5) * .32, dy: (Math.random() - .5) * .32,
        }));
    }

    function draw(time) {
        frame = requestAnimationFrame(draw);
        if (time - previous < 30) return;
        previous = time;
        context.clearRect(0, 0, width, height);
        const rgb = root.dataset.theme === "dark" ? "125, 185, 255" : "40, 100, 185";
        context.fillStyle = `rgba(${rgb}, .42)`;
        for (const [index, item] of particles.entries()) {
            item.x = (item.x + item.dx + width) % width;
            item.y = (item.y + item.dy + height) % height;
            context.fillRect(item.x, item.y, 2, 2);
            for (let i = index + 1; i < particles.length; i++) {
                const other = particles[i];
                const distance = Math.hypot(item.x - other.x, item.y - other.y);
                if (distance < 116) connect(item, other, rgb, .2 * (1 - distance / 116));
            }
            const pointerDistance = Math.hypot(item.x - pointer.x, item.y - pointer.y);
            if (pointerDistance < 130) connect(item, pointer, rgb, .26 * (1 - pointerDistance / 130));
        }
    }

    function connect(a, b, rgb, alpha) {
        context.strokeStyle = `rgba(${rgb}, ${alpha})`;
        context.beginPath();
        context.moveTo(a.x, a.y);
        context.lineTo(b.x, b.y);
        context.stroke();
    }

    function update() {
        cancelAnimationFrame(frame);
        resize();
        if (!reduced.matches && !small.matches && !document.hidden) {
            frame = requestAnimationFrame(draw);
        }
    }

    window.addEventListener("resize", update);
    window.addEventListener("pointermove", (event) => {
        pointer.x = event.clientX;
        pointer.y = event.clientY;
    }, { passive: true });
    document.documentElement.addEventListener("pointerleave", () => {
        pointer.x = pointer.y = -1000;
    });
    document.addEventListener("visibilitychange", update);
    reduced.addEventListener("change", update);
    small.addEventListener("change", update);
    update();
}
