/* Lightweight homepage spider cursor. It follows the pointer with a short, smooth lag. */
(function () {
  "use strict";
  if (window.matchMedia("(hover: none), (pointer: coarse), (prefers-reduced-motion: reduce)").matches) return;

  var spider = document.createElement("div");
  spider.id = "csi-cursor-spider";
  spider.setAttribute("aria-hidden", "true");
  spider.innerHTML = '<svg viewBox="0 0 64 64" role="presentation">' +
    '<path class="spider-leg left" d="M25 27 L15 20 L8 23 M24 32 L12 32 L5 38 M25 37 L15 45 L9 43 M29 40 L25 52 L19 55"/>' +
    '<path class="spider-leg right" d="M39 27 L49 20 L56 23 M40 32 L52 32 L59 38 M39 37 L49 45 L55 43 M35 40 L39 52 L45 55"/>' +
    '<ellipse class="spider-body" cx="32" cy="34" rx="10" ry="13"/>' +
    '<circle class="spider-body" cx="32" cy="19" r="7"/>' +
    '<circle class="spider-eye" cx="29.5" cy="18" r="1.3"/><circle class="spider-eye" cx="34.5" cy="18" r="1.3"/>' +
    '</svg>';
  document.body.appendChild(spider);

  var targetX = -100, targetY = -100, x = targetX, y = targetY;
  var visible = false, frame = 0, lastX = 0, lastY = 0;
  window.addEventListener("pointermove", function (event) {
    targetX = event.clientX + 18;
    targetY = event.clientY + 18;
    if (!visible) {
      x = targetX; y = targetY;
      spider.classList.add("is-visible");
      visible = true;
    }
    if (!frame) frame = requestAnimationFrame(animate);
  }, { passive: true });

  document.addEventListener("pointerleave", function () {
    spider.classList.remove("is-visible");
    visible = false;
  });

  function animate() {
    frame = 0;
    var dx = targetX - x, dy = targetY - y;
    x += dx * 0.24;
    y += dy * 0.24;
    var angle = Math.atan2(y - lastY, x - lastX) * 180 / Math.PI;
    if (Math.abs(dx) + Math.abs(dy) > 0.5) {
      spider.style.transform = "translate3d(" + (x - 24) + "px," + (y - 24) + "px,0) rotate(" + (angle * 0.12) + "deg)";
      lastX = x; lastY = y;
      frame = requestAnimationFrame(animate);
    } else {
      spider.style.transform = "translate3d(" + (x - 24) + "px," + (y - 24) + "px,0)";
    }
  }
})();
