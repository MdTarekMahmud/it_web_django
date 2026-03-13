document.addEventListener("DOMContentLoaded", () => {
    const animatedElements = document.querySelectorAll("[data-animate]");
    const header = document.querySelector(".site-header");
    const cursorGlow = document.querySelector(".cursor-glow");

    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            {
                threshold: 0.18,
                rootMargin: "0px 0px -40px 0px",
            }
        );

        animatedElements.forEach((element, index) => {
            element.style.transitionDelay = `${Math.min(index * 70, 280)}ms`;
            observer.observe(element);
        });
    } else {
        animatedElements.forEach((element) => element.classList.add("is-visible"));
    }

    const syncHeader = () => {
        if (!header) {
            return;
        }

        header.classList.toggle("is-scrolled", window.scrollY > 18);
    };

    syncHeader();
    window.addEventListener("scroll", syncHeader, { passive: true });

    if (cursorGlow && window.matchMedia("(pointer: fine)").matches) {
        document.addEventListener(
            "pointermove",
            (event) => {
                cursorGlow.style.opacity = "1";
                cursorGlow.style.left = `${event.clientX}px`;
                cursorGlow.style.top = `${event.clientY}px`;
            },
            { passive: true }
        );

        document.addEventListener("pointerleave", () => {
            cursorGlow.style.opacity = "0";
        });
    }
});
