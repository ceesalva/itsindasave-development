document.addEventListener("DOMContentLoaded", () => {
  // Add dashboard-only interactions here when the dashboard features are implemented.
  const currentPath = window.location.pathname;
  document.querySelectorAll(".sidebar-nav a").forEach(link => {
    if (link.getAttribute("href") === currentPath) {
      link.setAttribute("aria-current", "page");
    }
  });
});
