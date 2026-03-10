document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("theme-toggle");
    const icon = document.getElementById("theme-icon");
    if (!btn || !icon) return;

    function setTheme(theme) {
        document.documentElement.setAttribute("data-theme", theme);
        icon.textContent = theme === "dark" ? "☀️" : "🌙";
    }

    const theme = document.documentElement.getAttribute("data-theme") || "light";
    setTheme(theme);

    btn.addEventListener("click", () => {
        fetch("/toggle-theme/")
            .then(response => response.json())
            .then(data => {
                setTheme(data.theme);
                window.location.reload();
            });
    });
});