(() => {
  const body = document.body;

  // ---------- Мобильное меню ----------
  const menu = document.getElementById("mobile-menu");
  const menuOpen = document.querySelector("[data-menu-open]");

  if (menu && menuOpen) {
    const closeMenu = () => {
      if (menu.open) menu.close();
    };

    menuOpen.addEventListener("click", () => {
      menu.showModal();
      body.classList.add("menu-open");
      menuOpen.setAttribute("aria-expanded", "true");
    });

    menu.querySelectorAll("[data-menu-close]").forEach((el) => {
      el.addEventListener("click", closeMenu);
    });

    menu.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        if (link.getAttribute("href")?.startsWith("#")) closeMenu();
      });
    });

    menu.addEventListener("click", (event) => {
      if (event.target === menu) closeMenu();
    });

    menu.addEventListener("close", () => {
      body.classList.remove("menu-open");
      menuOpen.setAttribute("aria-expanded", "false");
      menuOpen.focus();
    });
  }

  // ---------- Маска телефона ----------
  const formatPhone = (raw) => {
    let digits = raw.replace(/\D/g, "");
    if (!digits) return "";
    if (digits.startsWith("8")) digits = "7" + digits.slice(1);
    if (!digits.startsWith("7")) digits = "7" + digits;
    digits = digits.slice(0, 11);

    const rest = digits.slice(1);
    let out = "+7";
    if (rest.length) out += ` (${rest.slice(0, 3)}`;
    if (rest.length >= 3) out += ")";
    if (rest.length > 3) out += ` ${rest.slice(3, 6)}`;
    if (rest.length > 6) out += `-${rest.slice(6, 8)}`;
    if (rest.length > 8) out += `-${rest.slice(8, 10)}`;
    return out;
  };

  document.querySelectorAll('input[type="tel"]').forEach((input) => {
    input.addEventListener("input", () => {
      const formatted = formatPhone(input.value);
      input.value = formatted;
      input.closest(".field")?.classList.remove("is-invalid");
    });
  });

  // ---------- Формы ----------
  const branchFromUrl = new URLSearchParams(window.location.search).get("branch");

  document.querySelectorAll("[data-form]").forEach((form) => {
    const branch = form.querySelector('select[name="branch"]');
    if (branch && branchFromUrl) {
      const option = [...branch.options].find((item) => item.value === branchFromUrl);
      if (option) branch.value = branchFromUrl;
    }

    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const name = form.querySelector('input[name="name"]');
      const phone = form.querySelector('input[name="phone"]');
      const age = form.querySelector('input[name="age"]');
      const consent = form.querySelector('input[name="consent"]');
      const invalid = [];

      const mark = (input, isInvalid) => {
        const field = input.closest(".field") || input.closest(".consent");
        field?.classList.toggle("is-invalid", isInvalid);
        if (isInvalid) invalid.push(input);
      };

      mark(name, name.value.trim().length < 2);
      mark(phone, phone.value.replace(/\D/g, "").length !== 11);
      mark(age, age.value.trim().length === 0);
      mark(branch, !branch.value);
      mark(consent, !consent.checked);

      form.querySelector(".form-error")?.remove();

      if (invalid.length) {
        const alert = document.createElement("div");
        alert.className = "form-error";
        alert.setAttribute("role", "alert");
        alert.textContent = "Проверьте поля: имя, телефон, возраст, филиал и согласие.";
        form.prepend(alert);
        invalid[0].focus();
        return;
      }

      // Демо-режим: заявка не отправляется. В рабочей версии — POST на сервер,
      // серверная валидация, honeypot + SmartCaptcha и подтверждение на e-mail.
      form.querySelectorAll(".field-grid, .consent, .hp, .btn, .form-note").forEach((el) => {
        el.hidden = true;
      });
      const success = form.querySelector(".form-success");
      if (success) {
        success.hidden = false;
        success.focus();
      }
      form.reset();
    });

    form.querySelectorAll("input, select").forEach((input) => {
      input.addEventListener("input", () => {
        input.closest(".field")?.classList.remove("is-invalid");
        input.closest(".consent")?.classList.remove("is-invalid");
      });
    });
  });

  // ---------- Фильтр галереи ----------
  const filters = document.querySelectorAll("[data-filter]");
  const galleryItems = [...document.querySelectorAll(".gallery__item")];
  let visibleItems = galleryItems;

  const applyFilter = (value) => {
    visibleItems = galleryItems.filter(
      (item) => value === "all" || item.dataset.category === value
    );
    galleryItems.forEach((item) => {
      item.hidden = !visibleItems.includes(item);
    });
    filters.forEach((button) => {
      const isActive = button.dataset.filter === value;
      button.classList.toggle("is-active", isActive);
      button.setAttribute("aria-pressed", String(isActive));
    });
  };

  filters.forEach((button) => {
    button.addEventListener("click", () => applyFilter(button.dataset.filter));
  });

  // ---------- Лайтбокс ----------
  const lightbox = document.getElementById("lightbox");
  if (lightbox) {
    const image = lightbox.querySelector("[data-lightbox-image]");
    const caption = lightbox.querySelector("[data-lightbox-caption]");
    const counter = lightbox.querySelector("[data-lightbox-count]");
    const prev = lightbox.querySelector("[data-lightbox-prev]");
    const next = lightbox.querySelector("[data-lightbox-next]");
    const close = lightbox.querySelector("[data-lightbox-close]");
    let currentIndex = 0;
    let trigger = null;

    const photos = () =>
      visibleItems
        .filter((item) => !item.hidden)
        .map((item) => item.querySelector("[data-lightbox]"))
        .filter(Boolean);

    const show = (index) => {
      const list = photos();
      if (!list.length) return;
      currentIndex = (index + list.length) % list.length;
      const button = list[currentIndex];
      image.src = button.dataset.full;
      image.alt = button.dataset.alt || "";
      caption.textContent = button.dataset.alt || "";
      counter.textContent = `${currentIndex + 1} / ${list.length}`;
    };

    document.querySelectorAll("[data-lightbox]").forEach((button) => {
      button.addEventListener("click", () => {
        trigger = button;
        const list = photos();
        const index = list.indexOf(button);
        show(index >= 0 ? index : 0);
        lightbox.showModal();
        body.classList.add("lightbox-open");
      });
    });

    prev?.addEventListener("click", () => show(currentIndex - 1));
    next?.addEventListener("click", () => show(currentIndex + 1));
    close?.addEventListener("click", () => lightbox.close());

    lightbox.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        show(currentIndex - 1);
      }
      if (event.key === "ArrowRight") {
        event.preventDefault();
        show(currentIndex + 1);
      }
    });

    lightbox.addEventListener("click", (event) => {
      if (event.target === lightbox) lightbox.close();
    });

    lightbox.addEventListener("close", () => {
      body.classList.remove("lightbox-open");
      trigger?.focus();
    });
  }
})();
