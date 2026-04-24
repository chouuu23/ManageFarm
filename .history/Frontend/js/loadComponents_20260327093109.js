// Load a component into a container
async function loadComponent(id, file) {
    const el = document.getElementById(id);
    if (!el) return;

    try {
        const res = await fetch(file);
        const html = await res.text();
        el.innerHTML = html;
    } catch (err) {
        console.error(`Error loading ${file}:`, err);
    }
}

// MAIN INIT FUNCTION
async function initLayout() {
    try {
        // Load sidebar
        await loadComponent("sidebar", "components/sidebar.html");

        // Load header
        await loadComponent("header-container", "components/header.html");

        // ✅ SET DATE AFTER HEADER IS LOADED (FIX ERROR)
        const dateEl = document.getElementById("datePill");
        if (dateEl) {
            dateEl.textContent = new Date().toLocaleDateString('en-GB', {
                weekday: 'short',
                day: 'numeric',
                month: 'short',
                year: 'numeric'
            });
        }

        // Load footer
        await loadComponent("footer-container", "components/footer.html");

        // Load user info (if function exists)
        // wait a bit to ensure DOM is updated
setTimeout(() => {
    if (typeof loadUserInfo === "function") {
        loadUserInfo();
    }
}, 100);

    } catch (err) {
        console.error("Layout Init Error:", err);
    }
}

// Run layout
initLayout();