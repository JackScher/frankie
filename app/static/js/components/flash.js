document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".flash-message").forEach(el => {
        // Stay visible for 3 seconds
        setTimeout(() => {
            // Start fading out
            el.classList.remove("opacity-100");
            el.classList.add("opacity-0");

            // Remove after the fade animation finishes
            setTimeout(() => {
                el.remove();
            }, 700);
        }, 3000);
    });
});
