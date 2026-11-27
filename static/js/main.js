
document.addEventListener("DOMContentLoaded", () => {

    // Menú lateral
    const sidebar = document.getElementById("sidebar");
    const sidebarToggle = document.getElementById("sidebarToggle");

    if (sidebar && sidebarToggle) {

        sidebarToggle.addEventListener("click", () => {
            sidebar.classList.toggle("open");
        });

        // Cerrar menú al hacer clic fuera, en pantallas pequeñas
        document.addEventListener("click", (event) => {

            const isMobile = window.innerWidth <= 991;

            if (
                isMobile &&
                sidebar.classList.contains("open") &&
                !sidebar.contains(event.target) &&
                !sidebarToggle.contains(event.target)
            ) {
                sidebar.classList.remove("open");
            }

        });

    }

});
