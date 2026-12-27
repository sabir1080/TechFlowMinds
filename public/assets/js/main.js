/* TechFlow Minds site script: English/Urdu toggle, hero flow animation, preview forms. */
(function () {
  "use strict";
  var urEl = document.getElementById("i18n-ur");
  var UR = urEl ? JSON.parse(urEl.textContent) : {};
  var EN = {};
  document.querySelectorAll("[data-i18n]").forEach(function (el) {
    if (!(el.dataset.i18n in EN)) EN[el.dataset.i18n] = el.textContent;
  });
  document.querySelectorAll("[data-i18n-html]").forEach(function (el) {
    EN[el.dataset.i18nHtml] = el.innerHTML;
  });

  /* Contact links carry a Roman Urdu message in data-href-ur; keep the English one to switch back. */
  document.querySelectorAll("[data-href-ur]").forEach(function (a) { a.dataset.hrefEn = a.getAttribute("href"); });
  /* Email links: phones open their mail app (mailto); computers usually have none, so open Gmail's compose window. */
  var isPhone = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent);
  document.querySelectorAll("a[data-gmail]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      if (isPhone) return;
      e.preventDefault();
      var url = document.documentElement.lang === "ur" ? a.dataset.gmailUr : a.dataset.gmail;
      var w = window.open(url, "_blank");
      if (w) { try { w.opener = null; } catch (x) {} } else { window.location.href = url; }
    });
  });
  /* Copy the email address, for people who use another mail service. */
  document.querySelectorAll(".copy-email").forEach(function (b) {
    b.addEventListener("click", function () {
      var label = b.querySelector("span"), done = function () {
        var old = label.textContent;
        label.textContent = document.documentElement.lang === "ur" ? (UR["c.copied"] || "Copied") : "Copied";
        setTimeout(function () { label.textContent = old; }, 1800);
      };
      var fallback = function () {
        var t = document.createElement("textarea"); t.value = b.dataset.copy; document.body.appendChild(t);
        t.select(); try { document.execCommand("copy"); done(); } catch (x) {} t.remove();
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(b.dataset.copy).then(done, fallback);
      } else { fallback(); }
    });
  });

  /* Option texts in English, for the WhatsApp message (the visible text changes with the language). */
  document.querySelectorAll("option").forEach(function (o) { o.dataset.en = o.textContent; });

  function setLang(l) {
    var d = l === "ur" ? UR : EN;
    document.querySelectorAll("[data-href-ur]").forEach(function (a) {
      a.setAttribute("href", l === "ur" ? a.dataset.hrefUr : a.dataset.hrefEn);
    });
    document.documentElement.lang = l === "ur" ? "ur" : "en";
    document.documentElement.dir = l === "ur" ? "rtl" : "ltr";
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var v = d[el.dataset.i18n]; if (v) el.textContent = v;
    });
    document.querySelectorAll("[data-i18n-html]").forEach(function (el) {
      var v = d[el.dataset.i18nHtml]; if (v) el.innerHTML = v;
    });
    document.querySelectorAll(".lang button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.l === l));
    });
    try { localStorage.setItem("tfm-lang", l); } catch (e) {}
  }
  document.querySelectorAll(".lang button").forEach(function (b) {
    b.addEventListener("click", function () { setLang(b.dataset.l); });
  });
  var saved = "en";
  try { saved = localStorage.getItem("tfm-lang") || "en"; } catch (e) {}
  if (saved === "ur") setLang("ur");

  /* The site is static, so a form sends its request as a pre-filled WhatsApp message. */
  var WA = "923453231545";
  document.querySelectorAll("form.js-form").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      /* The message is in English, or in Roman Urdu while the page is in Urdu. */
      var roman = document.documentElement.lang === "ur";
      var LABELS = {
        "f-name": ["Name", "Naam"], "f-phone": ["Phone / WhatsApp", "Phone / WhatsApp"],
        "f-product": ["Product", "Product"], "f-msg": ["Message", "Paigham"],
        "f-budget": ["Budget", "Budget"], "f-time": ["Needed by", "Kab tak chahiye"]
      };
      var lines = [];
      f.querySelectorAll("input, select, textarea").forEach(function (field) {
        if (!field.id || !field.value.trim()) return;
        var lab = LABELS[field.id];
        var name = lab ? lab[roman ? 1 : 0] : field.id;
        var v = field.tagName === "SELECT" ? (field.options[field.selectedIndex].dataset.en || field.options[field.selectedIndex].text) : field.value.trim();
        lines.push(name + ": " + v);
      });
      var name = f.querySelector("#f-name"), phone = f.querySelector("#f-phone");
      var bad = [name, phone].filter(function (x) { return x && !x.value.trim(); });
      var err = f.querySelector(".form-error");
      if (bad.length) { if (err) err.hidden = false; bad[0].focus(); return; }
      if (err) err.hidden = true;
      var text = (roman ? "Assalam-o-Alaikum TechFlow Minds,\nWebsite se darkhwast:\n"
                        : "Assalam-o-Alaikum TechFlow Minds,\nRequest from the website:\n") + lines.join("\n");
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(text);
      var n = f.querySelector(".note"); if (n) n.hidden = false;
      // Without the "noopener" feature window.open returns the new tab, so a blocked popup
      // can be told apart from an opened one; the opener link is cut by hand.
      var w = window.open(url, "_blank");
      if (w) { try { w.opener = null; } catch (x) {} } else { window.location.href = url; }
    });
  });

  /* Flow-field canvas: streamlines drifting across the hero. */
  var c = document.getElementById("flow");
  if (!c) return;
  var x = c.getContext("2d");
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var W, H, P = [], t = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
  var warm = getComputedStyle(document.body).getPropertyValue("--flow-warm").trim() || "240,164,88";
  function mk() { return { x: Math.random() * W, y: Math.random() * H, life: 60 + Math.random() * 160, warm: Math.random() < .12 }; }
  function size() {
    var r = c.getBoundingClientRect(); W = r.width; H = r.height;
    c.width = W * dpr; c.height = H * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0);
    x.fillStyle = "#071A1E"; x.fillRect(0, 0, W, H);
    P = Array.from({ length: Math.round(W * H / 2600) }, mk);
  }
  function ang(px, py) { return Math.sin(px * .0032 + t * .0004) * 1.6 + Math.cos(py * .0045 - t * .0003) * 1.3 + Math.sin((px + py) * .0016) * .8; }
  function step() {
    x.fillStyle = "rgba(7,26,30,0.07)"; x.fillRect(0, 0, W, H); x.lineWidth = 1.1;
    for (var i = 0; i < P.length; i++) {
      var p = P[i], a = ang(p.x, p.y), nx = p.x + Math.cos(a) * 1.4 + .35, ny = p.y + Math.sin(a) * 1.4;
      x.strokeStyle = p.warm ? "rgba(" + warm + ",0.55)" : "rgba(44,196,181,0.45)";
      x.beginPath(); x.moveTo(p.x, p.y); x.lineTo(nx, ny); x.stroke();
      p.x = nx; p.y = ny;
      if (--p.life < 0 || p.x < 0 || p.x > W || p.y < 0 || p.y > H) Object.assign(p, mk());
    }
    t++;
  }
  size(); window.addEventListener("resize", size);
  if (reduce) { for (var i = 0; i < 220; i++) step(); return; }
  for (var j = 0; j < 120; j++) step();
  (function loop() { step(); requestAnimationFrame(loop); })();
})();

/* Only one video plays at a time: starting one pauses the others ("play" does not bubble, so listen in capture) */
document.addEventListener("play", function (e) {
  document.querySelectorAll("video, audio").forEach(function (m) {
    if (m !== e.target && !m.paused) m.pause();
  });
}, true);

/* YouTube videos: swap the poster for the player on click. Starting any video puts the other players back to posters. */
(function () {
  var open = null; // {frame, link} of the YouTube player on the page
  function close() {
    if (open) { open.frame.replaceWith(open.link); open = null; }
  }
  document.querySelectorAll("a[data-yt]").forEach(function (link) {
    link.addEventListener("click", function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      close();
      document.querySelectorAll("video, audio").forEach(function (m) { m.pause(); });
      var frame = document.createElement("iframe");
      frame.title = link.getAttribute("aria-label");
      frame.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
      frame.allowFullscreen = true;
      frame.referrerPolicy = "strict-origin-when-cross-origin";
      frame.src = "https://www.youtube-nocookie.com/embed/" + link.dataset.yt + "?autoplay=1&playsinline=1&rel=0";
      link.replaceWith(frame);
      open = { frame: frame, link: link };
      frame.focus();
    });
  });
  document.addEventListener("play", close, true);
})();
