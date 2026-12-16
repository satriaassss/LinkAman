(() => {
  const toggle = document.getElementById("menuToggle");
  const nav = document.getElementById("navLinks");
  function closeMenu() {
    if (!toggle || !nav) return;
    nav.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.textContent = "☰";
  }
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "×" : "☰";
    });
    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => closeMenu());
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("open")) closeMenu();
    });
    window.addEventListener("pageshow", (e) => {
      if (e.persisted) closeMenu();
    });
  }
  window.LinkAman = {
    escapeHTML(value) {
      return String(value ?? "").replace(
        /[&<>"']/g,
        (c) =>
          ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;",
          })[c],
      );
    },
    formatDate(value) {
      const d = new Date(value);
      return Number.isNaN(d.getTime())
        ? value
        : d.toLocaleString("id-ID", {
            dateStyle: "medium",
            timeStyle: "short",
          });
    },
    percent(value) {
      return `${(Number(value || 0) * 100).toFixed(2)}%`;
    },
    async request(url, options = {}) {
      const response = await fetch(url, {
        headers: {
          "Content-Type": "application/json",
          ...(options.headers || {}),
        },
        ...options,
      });
      const body = await response.json().catch(() => ({}));
      if (!response.ok || body.success === false)
        throw new Error(body.error || "Permintaan gagal diproses.");
      return body;
    },
  };
})();
