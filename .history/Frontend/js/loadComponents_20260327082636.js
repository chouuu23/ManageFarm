async function loadComponent(id, file) {
    const el = document.getElementById(id);
    if (!el) return;

    const res = await fetch(file);
    const html = await res.text();
    el.innerHTML = html;
}

// ✅ MAIN INIT FUNCTION
async function initLayout() {
    await loadComponent("sidebar", "components/sidebar.html");
    await loadComponent("header-container", "components/header.html");
    await loadComponent("footer-container", "components/footer.html");

    // ✅ IMPORTANT: call after sidebar is ready
    if (typeof loadUserInfo === "function") {
        loadUserInfo();
    }
}

initLayout();