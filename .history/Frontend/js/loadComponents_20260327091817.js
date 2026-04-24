async function loadComponent(id, file) {
    const el = document.getElementById(id);
    if (!el) return;

    try {
        const res = await fetch(file);
        const html = await res.text();
        el.innerHTML = html;
    } catch (err) {
        console.error("Error loading:", file);
    }
}

// LOAD ALL COMPONENTS
async function initLayout() {
    await loadComponent("sidebar", "components/sidebar.html");
    await loadComponent("header-container", "components/header.html");
    await loadComponent("footer-container", "components/footer.html");

    // ✅ AFTER LOAD → set user info
    loadUserInfo();
}

initLayout();