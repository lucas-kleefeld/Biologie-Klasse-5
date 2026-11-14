/* Modelle der Reihe 1: Biologie – die Lehre vom Leben. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  function daten(id) { var s = $(id); return s ? JSON.parse(s.textContent) : null; }
  function mischen(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  /* ---------------------------------------------------------- Lebt das? */
  function kennzeichenCheck() {
    var box = $("kc"), D = daten("kc-daten"); if (!box || !D) return;
    var tab = box.querySelector(".kc-tabelle"), zeilen = $("kc-zeilen"), knopf = $("kc-pruefen"), erg = $("kc-ergebnis");
    var ding = null, antworten = [];
    var fragen = D.kennzeichen.map(function (k) { return "Zeigt es " + k + "?"; }).concat(["Ist es also ein Lebewesen?"]);

    function bereit() { knopf.disabled = antworten.filter(function (a) { return a != null; }).length < fragen.length; }
    function waehle(nr) {
      ding = D.dinge[nr]; antworten = fragen.map(function () { return null; });
      box.querySelectorAll(".kc-ding").forEach(function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-nr") === nr ? "true" : "false"); });
      tab.hidden = false; $("kc-name").textContent = ding.name; erg.innerHTML = ""; zeilen.innerHTML = "";
      fragen.forEach(function (f, i) {
        var z = el("div", { class: "kc-zeile" + (i === fragen.length - 1 ? " kc-schluss" : "") });
        z.appendChild(el("span", { class: "kc-frage" }, f));
        var g = el("div", { class: "kc-wahl", role: "group", "aria-label": f });
        ["ja", "nein"].forEach(function (w) {
          var b = el("button", { type: "button", class: "knopf klein leise", "aria-pressed": "false" }, w);
          b.addEventListener("click", function () {
            antworten[i] = w === "ja";
            g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
            z.classList.remove("richtig", "falsch"); var alt = z.querySelector(".kc-erkl"); if (alt) alt.remove();
            bereit();
          });
          g.appendChild(b);
        });
        z.appendChild(g); zeilen.appendChild(z);
      });
      bereit();
    }
    knopf.addEventListener("click", function () {
      var ok = 0;
      zeilen.querySelectorAll(".kc-zeile").forEach(function (z, i) {
        var alt = z.querySelector(".kc-erkl"); if (alt) alt.remove();
        var stimmt, text;
        if (i < D.kennzeichen.length) {
          var soll = ding.werte[i];
          stimmt = soll === 0 || (soll === 1) === antworten[i];
          text = ding.erkl[i];
        } else {
          stimmt = ding.lebt === antworten[i];
          text = ding.lebt ? "Es zeigt alle Kennzeichen des Lebendigen, also ist es ein Lebewesen." : "Es zeigt nicht alle Kennzeichen des Lebendigen, also ist es kein Lebewesen.";
        }
        if (stimmt) ok++;
        z.classList.add(stimmt ? "richtig" : "falsch");
        z.appendChild(el("p", { class: "kc-erkl" }, (stimmt ? "✓ " : "✗ ") + text));
      });
      erg.textContent = ok + " von " + fragen.length + " Antworten passen. " + (ok === fragen.length ? "Super! Wähle das nächste Beispiel." : "Lies die Erklärungen und versuche es noch einmal.");
    });
    box.querySelectorAll(".kc-ding").forEach(function (b) { b.addEventListener("click", function () { waehle(+b.getAttribute("data-nr")); }); });
  }

  /* ---------------------------------------------------------- Bodentiere bestimmen */
  function bestimmen() {
    var box = $("bs"), D = daten("bs-daten"); if (!box || !D) return;
    var reihe = mischen(Object.keys(D.namen)), pos = 0, knoten = "1", weg = [], richtig = 0;
    var bild = $("bs-bild"), frage = $("bs-frage"), wegEl = $("bs-weg"), knoepfe = $("bs-knoepfe"), erg = $("bs-ergebnis"), stand = $("bs-stand");

    function tierZeigen() {
      var t = box.parentNode.querySelector('#bs-vorlagen template[data-tier="' + reihe[pos] + '"]');
      bild.innerHTML = t.innerHTML;
      knoten = "1"; weg = []; erg.innerHTML = ""; knoepfe.hidden = false; frageZeigen();
      stand.textContent = "Tier " + (pos + 1) + " von " + reihe.length + " · richtig bestimmt: " + richtig;
    }
    function frageZeigen() { frage.textContent = D.baum[knoten][0]; wegEl.textContent = weg.length ? "Dein Weg: " + weg.join(" → ") : "Frage 1"; }
    function knopf(text, fn) { var b = el("button", { type: "button", class: "knopf" }, text); b.addEventListener("click", fn); return b; }
    function antwort(ja) {
      var n = D.baum[knoten], ziel = ja ? n[1] : n[2];
      weg.push((ja ? "ja" : "nein"));
      if (ziel.charAt(0) !== "=") { knoten = ziel; frageZeigen(); return; }
      var name = ziel.slice(1); knoepfe.hidden = true;
      wegEl.textContent = "Dein Weg: " + weg.join(" → ");
      frage.textContent = "Ergebnis: " + D.namen[name];
      erg.innerHTML = "";
      if (name === reihe[pos]) {
        richtig++;
        erg.appendChild(el("p", { class: "rueckmeldung gut" }, "Richtig bestimmt! Das ist wirklich: " + D.namen[name] + "."));
        erg.appendChild(pos < reihe.length - 1 ? knopf("Nächstes Tier", function () { pos++; tierZeigen(); })
          : knopf("Alle Tiere bestimmt. Noch einmal?", function () { reihe = mischen(reihe); pos = 0; richtig = 0; tierZeigen(); }));
      } else {
        erg.appendChild(el("p", { class: "rueckmeldung schlecht" }, "Das passt nicht. Schau dir das Tier noch einmal genau an und zähle die Beine nach."));
        erg.appendChild(knopf("Noch einmal bestimmen", function () { knoten = "1"; weg = []; erg.innerHTML = ""; knoepfe.hidden = false; frageZeigen(); }));
      }
      stand.textContent = "Tier " + (pos + 1) + " von " + reihe.length + " · richtig bestimmt: " + richtig;
    }
    knoepfe.querySelectorAll("button").forEach(function (b) { b.addEventListener("click", function () { antwort(b.getAttribute("data-antwort") === "ja"); }); });
    tierZeigen();
  }

  /* ---------------------------------------------------------- Lupensuche */
  function lupe() {
    var box = $("lp"), D = daten("lp-daten"); if (!box || !D) return;
    var svg = $("lp-bild"), kreis = $("lp-kreis"), rand = $("lp-rand"), gross = $("lp-gross"), griff = $("lp-griff"), regler = $("lp-v");
    var x = 300, y = 200, v = 3, gefunden = {};
    var NS = "http://www.w3.org/2000/svg";
    function setze() {
      kreis.setAttribute("cx", x); kreis.setAttribute("cy", y); rand.setAttribute("cx", x); rand.setAttribute("cy", y);
      gross.setAttribute("transform", "translate(" + x + " " + y + ") scale(" + v + ") translate(" + (-x) + " " + (-y) + ")");
      griff.setAttribute("x", x + 50); griff.setAttribute("y", y + 50); griff.setAttribute("transform", "rotate(45 " + (x + 50) + " " + (y + 50) + ")");
    }
    function punkt(ev) {
      var p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY;
      var q = p.matrixTransform(svg.getScreenCTM().inverse());
      x = Math.max(0, Math.min(600, q.x)); y = Math.max(0, Math.min(400, q.y)); setze();
    }
    svg.addEventListener("pointermove", punkt);
    svg.addEventListener("pointerdown", punkt);
    svg.addEventListener("keydown", function (e) {
      var d = { ArrowLeft: [-15, 0], ArrowRight: [15, 0], ArrowUp: [0, -15], ArrowDown: [0, 15] }[e.key];
      if (d) { e.preventDefault(); x = Math.max(0, Math.min(600, x + d[0])); y = Math.max(0, Math.min(400, y + d[1])); setze(); }
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pruefeUnterLupe(); }
    });
    svg.setAttribute("tabindex", "0");
    function finde(name) {
      if (gefunden[name]) return;
      gefunden[name] = true;
      svg.querySelectorAll('.lp-tier[data-tier="' + name + '"]').forEach(function (g) {
        var b = g.getBBox(), c = document.createElementNS(NS, "circle");
        c.setAttribute("cx", b.x + b.width / 2); c.setAttribute("cy", b.y + b.height / 2); c.setAttribute("r", Math.max(b.width, b.height) / 2 + 4);
        c.setAttribute("class", "lp-ring"); g.appendChild(c);
      });
      var li = box.querySelector('#lp-liste li[data-tier="' + name + '"]'); li.textContent = "✓ " + D[name]; li.classList.add("gefunden");
      var n = Object.keys(gefunden).length, ges = Object.keys(D).length;
      $("lp-text").textContent = "Gefunden: " + n + " von " + ges + (n === ges ? ". Alle entdeckt, toll!" : "");
    }
    function pruefeUnterLupe() {
      Object.keys(D).forEach(function (name) {
        var g = svg.querySelector('#lp-normal .lp-tier[data-tier="' + name + '"]'), b = g.getBBox();
        var cx = b.x + b.width / 2, cy = b.y + b.height / 2;
        if (Math.hypot(cx - x, cy - y) < 70 / v + 6) finde(name);
      });
    }
    gross.addEventListener("click", function (e) { var g = e.target.closest(".lp-tier"); if (g) finde(g.getAttribute("data-tier")); });
    regler.addEventListener("input", function () { v = +regler.value; $("lp-v-t").textContent = v + "-fach"; setze(); });
    setze();
  }

  function start() { kennzeichenCheck(); bestimmen(); lupe(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
