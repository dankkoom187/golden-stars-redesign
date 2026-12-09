// Пилот: мобильное меню. Без JS остаётся <details>, меню всё равно открывается.
(() => {
  const menus = document.querySelectorAll("[data-menu]");
  if (!menus.length) return;

  const closeAll = (except) => {
    menus.forEach((menu) => {
      if (menu !== except) menu.removeAttribute("open");
    });
  };

  menus.forEach((menu) => {
    menu.addEventListener("click", (event) => {
      if (event.target.closest("a")) menu.removeAttribute("open");
    });

    menu.addEventListener("toggle", () => {
      document.body.classList.toggle("menu-open", [...menus].some((m) => m.open));
    });

    document.addEventListener("click", (event) => {
      if (!menu.contains(event.target)) menu.removeAttribute("open");
    });
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    menus.forEach((menu) => {
      if (!menu.hasAttribute("open")) return;
      menu.removeAttribute("open");
      menu.querySelector("summary")?.focus();
    });
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 1080) closeAll();
  });
})();
