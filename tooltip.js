(function () {
  "use strict";

  const tipEl = document.createElement("div");
  tipEl.className = "hover-tooltip";
  tipEl.setAttribute("role", "tooltip");
  tipEl.setAttribute("aria-hidden", "true");

  const titleEl = document.createElement("span");
  titleEl.className = "hover-tooltip-title";

  const bodyEl = document.createElement("span");
  tipEl.appendChild(titleEl);
  tipEl.appendChild(bodyEl);
  document.body.appendChild(tipEl);

  let activeTarget = null;

  function positionAt(clientX, clientY) {
    const pad = 14;
    const rect = tipEl.getBoundingClientRect();
    let left = clientX + pad;
    let top = clientY + pad;

    if (left + rect.width > window.innerWidth - 10) {
      left = Math.max(10, clientX - rect.width - pad);
    }
    if (top + rect.height > window.innerHeight - 10) {
      top = Math.max(10, clientY - rect.height - pad);
    }
    tipEl.style.left = left + "px";
    tipEl.style.top = top + "px";
  }

  function showTooltip(target, x, y) {
    const text = target.getAttribute("data-tip");
    if (!text) return;
    const title = target.getAttribute("data-tip-title") || "";

    titleEl.textContent = title;
    titleEl.style.display = title ? "block" : "none";
    bodyEl.textContent = text;

    tipEl.classList.add("visible");
    tipEl.setAttribute("aria-hidden", "false");
    activeTarget = target;
    positionAt(x, y);
  }

  function hideTooltip() {
    tipEl.classList.remove("visible");
    tipEl.setAttribute("aria-hidden", "true");
    activeTarget = null;
  }

  document.addEventListener("mouseover", function (e) {
    const target = e.target.closest("[data-tip]");
    if (!target) return;
    showTooltip(target, e.clientX, e.clientY);
  });

  document.addEventListener("mousemove", function (e) {
    if (!activeTarget) return;
    positionAt(e.clientX, e.clientY);
  });

  document.addEventListener("mouseout", function (e) {
    if (!activeTarget) return;
    const leaving = e.target.closest("[data-tip]");
    const entering = e.relatedTarget ? e.relatedTarget.closest("[data-tip]") : null;
    if (leaving && entering !== activeTarget) {
      hideTooltip();
    }
  });

  document.addEventListener("focusin", function (e) {
    const target = e.target.closest("[data-tip]");
    if (!target) return;
    const r = target.getBoundingClientRect();
    showTooltip(target, r.left + r.width / 2, r.bottom);
  });

  document.addEventListener("focusout", function (e) {
    if (activeTarget && e.target.closest("[data-tip]") === activeTarget) {
      hideTooltip();
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") hideTooltip();
  });
})();
