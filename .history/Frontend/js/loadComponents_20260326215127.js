async function loadComponent(id, file) {
    let res = await fetch(file);
    let data = await res.text();
    document.getElementById(id).innerHTML = data;
}

/* LOAD ALL */
window.onload = function () {
    loadComponent("sidebar-container", "components/sidebar.html");
    loadComponent("header-container", "components/header.html");
    loadComponent("footer-container", "components/footer.html");
};

/* LOGOUT FUNCTION (global) */
function logout(){
    localStorage.clear();
    location.href = "index.html";
}