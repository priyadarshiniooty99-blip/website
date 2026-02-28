// Minimal Vanilla JS for Mobile Nav Toggle & Theme Switching
document.addEventListener("DOMContentLoaded", () => {
    // Mobile Nav
    const toggles = document.querySelectorAll(".mobile-toggle");
    toggles.forEach(toggle => {
        toggle.addEventListener("click", () => {
            alert("Mobile Menu Triggered (Expand to implement overlay logic)");
        });
    });

    // Theme Switcher
    const themeToggles = document.querySelectorAll(".theme-toggle");
    
    // Set initial button icon state
    function updateIcon() {
        const currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
        themeToggles.forEach(btn => {
            btn.textContent = currentTheme === 'dark' ? '☀️' : '🌙';
        });
    }
    
    updateIcon();

    themeToggles.forEach(btn => {
        btn.addEventListener("click", () => {
            const currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            updateIcon();

            // Tiny bounce animation
            btn.style.transform = "scale(0.8)";
            setTimeout(() => { btn.style.transform = "scale(1)"; }, 150);
        });
    });
});
