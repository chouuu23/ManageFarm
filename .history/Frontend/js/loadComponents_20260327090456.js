async function loadComponent(id, file) {
    const res = await fetch(file);
    const html = await res.text();
    document.getElementById(id).innerHTML = html;
}

// LOAD ALL COMPONENTS
loadComponent("sidebar", "components/sidebar.html");
loadComponent("header-container", "components/header.html");
loadComponent("footer-container", "components/footer.html");
/* LOGOUT FUNCTION (global) */
function logout(){
    localStorage.clear();
    location.href = "index.html";
}