/* Modelle der Reihe 5: Nutzpflanzen. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  function zufallNormal() { var u = 1 - Math.random(), v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

  /* ---------------------------------------------------------- Züchtung */
  function zuechtung() {
    var box = $("zu"); if (!box) return;
    var feld = $("zu-feld"), weiter = $("zu-weiter"), gen, pflanzen, gewaehlt, verlauf;
    var N = 8;

    function pflanzeSvg(n) {
      var reihen = Math.max(2, Math.ceil(n / 2)), h = Math.min(130, 8 + reihen * 5.5), w = Math.min(26, 8 + n * 0.35);
      var s = '<svg class="ill" viewBox="-40 -170 80 200" aria-hidden="true"><path class="k-gruen" stroke-width="4" fill="none" d="M0 30 V -' + (h * 0.4).toFixed(0) + '"/>';
      s += '<path class="s f-gruen" d="M0 0 C -22 -10, -30 -26, -34 -40 C -18 -30, -6 -18, 0 -10 Z"/><path class="s f-gruen" d="M0 -10 C 22 -20, 30 -36, 32 -52 C 18 -40, 6 -28, 0 -20 Z"/>';
      var cy = -h * 0.4 - h / 2;
      s += '<ellipse class="s f-gelb" cx="0" cy="' + cy.toFixed(1) + '" rx="' + (w / 2).toFixed(1) + '" ry="' + (h / 2).toFixed(1) + '"/>';
      for (var r = 1; r < reihen; r++) {
        var y = cy - h / 2 + r * (h / reihen);
        s += '<path class="s2" fill="none" d="M' + (-w / 2 + 2).toFixed(1) + ' ' + y.toFixed(1) + ' H ' + (w / 2 - 2).toFixed(1) + '"/>';
      }
      return s + '</svg>';
    }
    function zeigen() {
      feld.innerHTML = ""; gewaehlt = [];
      pflanzen.forEach(function (n, i) {
        var b = el("button", { type: "button", class: "zu-pflanze", "aria-pressed": "false", "aria-label": "Pflanze " + (i + 1) + " mit " + n + " Körnern" });
        b.innerHTML = pflanzeSvg(n);
        b.appendChild(el("span", {}, n + " Körner"));
        b.addEventListener("click", function () {
          var k = gewaehlt.indexOf(i);
          if (k >= 0) gewaehlt.splice(k, 1); else { if (gewaehlt.length === 2) { var alt = gewaehlt.shift(); feld.children[alt].setAttribute("aria-pressed", "false"); } gewaehlt.push(i); }
          b.setAttribute("aria-pressed", gewaehlt.indexOf(i) >= 0 ? "true" : "false");
          weiter.disabled = gewaehlt.length !== 2;
          $("zu-text").textContent = gewaehlt.length === 2 ? "Gute Wahl? Säe jetzt die Samen dieser zwei Pflanzen aus." : "Wähle " + (2 - gewaehlt.length) + " weitere Pflanze" + (gewaehlt.length === 1 ? "" : "n") + " aus.";
        });
        feld.appendChild(b);
      });
      var mittel = pflanzen.reduce(function (a, b) { return a + b; }, 0) / N;
      verlauf[gen - 1] = mittel;
      $("zu-kopf").innerHTML = "<strong>Generation " + gen + "</strong> · durchschnittlich " + mittel.toFixed(1) + " Körner pro Pflanze";
      weiter.disabled = true;
      diagramm();
    }
    function diagramm() {
      var svg = $("zu-diagramm"), x0 = 60, y0 = 20, w = 560, h = 160, maxG = Math.max(10, verlauf.length), maxY = Math.max(40, Math.ceil(Math.max.apply(null, verlauf) / 10) * 10);
      function px(g) { return x0 + (g - 1) / (maxG - 1) * w; }
      function py(v) { return y0 + h - v / maxY * h; }
      var s = '<path class="s" fill="none" d="M' + x0 + ' ' + y0 + ' V ' + (y0 + h) + ' H ' + (x0 + w) + '"/>';
      for (var v = 0; v <= maxY; v += maxY / 4) s += '<path class="s2" opacity=".2" d="M' + x0 + ' ' + py(v).toFixed(0) + ' H ' + (x0 + w) + '"/><text class="hk" x="' + (x0 - 8) + '" y="' + (py(v) + 5).toFixed(0) + '" text-anchor="end">' + v + '</text>';
      for (var g = 1; g <= maxG; g++) s += '<text class="hk" x="' + px(g).toFixed(0) + '" y="' + (y0 + h + 22) + '" text-anchor="middle">' + g + '</text>';
      s += '<text class="hk" x="' + (x0 + w) + '" y="' + (y0 + h + 40) + '" text-anchor="end">Generation</text><text class="hk" x="4" y="12">Körner</text>';
      s += '<path class="k-bernstein" stroke-width="3" fill="none" d="M' + verlauf.map(function (v, i) { return px(i + 1).toFixed(0) + ' ' + py(v).toFixed(0); }).join(" L ") + '"/>';
      verlauf.forEach(function (v, i) { s += '<circle class="s f-gelb" cx="' + px(i + 1).toFixed(0) + '" cy="' + py(v).toFixed(0) + '" r="5"/>'; });
      svg.innerHTML = s;
    }
    function neu() {
      gen = 1; verlauf = [];
      pflanzen = []; for (var i = 0; i < N; i++) pflanzen.push(Math.max(4, Math.round(8 + zufallNormal() * 2)));
      $("zu-text").textContent = "Das sind deine wilden Teosinte-Pflanzen. Wähle zwei Pflanzen aus.";
      zeigen();
    }
    weiter.addEventListener("click", function () {
      var eltern = (pflanzen[gewaehlt[0]] + pflanzen[gewaehlt[1]]) / 2, alt = verlauf[gen - 1];
      gen++;
      pflanzen = []; for (var i = 0; i < N; i++) pflanzen.push(Math.max(3, Math.round(eltern * (1 + zufallNormal() * 0.16))));
      zeigen();
      var mittel = verlauf[gen - 1];
      $("zu-text").textContent = (mittel > alt + 0.5 ? "Die neue Generation hat im Durchschnitt mehr Körner als die vorige. " : mittel < alt - 0.5 ? "Die neue Generation hat im Durchschnitt weniger Körner. " : "Kaum Veränderung. ") +
        (gen >= 10 ? "Nach " + gen + " Generationen: Vergleiche mit Generation 1 im Diagramm!" : "Wähle wieder zwei Pflanzen aus.");
    });
    $("zu-neu").addEventListener("click", neu);
    neu();
  }

  /* ---------------------------------------------------------- Stärkenachweis */
  function staerke() {
    var box = $("st"), D = (function () { var s = $("st-daten"); return s ? JSON.parse(s.textContent) : null; })(); if (!box || !D) return;
    var probe = null, vermutung = null, getestet = {};
    var FORMEN = {
      kartoffel: '<ellipse class="s f-gelb-weich" cx="150" cy="140" rx="80" ry="54"/>',
      brot: '<path class="s f-sand" d="M80 180 V 110 C 80 80, 220 80, 220 110 V 180 Z"/><path class="s f-gelb-weich" d="M92 172 V 116 C 92 96, 208 96, 208 116 V 172 Z"/>',
      nudeln: '<path class="s f-gelb" fill="none" stroke-width="8" d="M90 150 C 120 110, 140 190, 170 140 C 190 110, 210 170, 220 130 M 96 170 C 130 140, 150 200, 200 160"/>',
      reis: Array.apply(null, Array(24)).map(function (_, k) { return '<ellipse class="s2 f-weiss" cx="' + (100 + (k % 8) * 14) + '" cy="' + (120 + Math.floor(k / 8) * 16 + (k % 2) * 5) + '" rx="7" ry="4" transform="rotate(' + (k * 37 % 80 - 40) + ' ' + (100 + (k % 8) * 14) + ' ' + (120 + Math.floor(k / 8) * 16) + ')"/>'; }).join(""),
      banane: '<path class="s f-gruen-weich" d="M70 120 C 110 190, 200 190, 240 120 C 200 160, 110 160, 70 120 Z"/>',
      apfel: '<path class="s f-gelb-weich" d="M150 90 C 110 70, 80 100, 84 140 C 88 180, 120 196, 150 186 C 180 196, 212 180, 216 140 C 220 100, 190 70, 150 90 Z"/><path class="s2" fill="none" d="M150 120 v 30"/>',
      gurke: '<ellipse class="s f-gruen-weich" cx="150" cy="140" rx="70" ry="44"/><ellipse class="s2 f-gruen" cx="150" cy="140" rx="70" ry="44" fill="none"/>' + [130, 150, 170].map(function (x) { return '<ellipse class="s2 f-weiss" cx="' + x + '" cy="140" rx="4" ry="7"/>'; }).join(""),
      kaese: '<path class="s f-gelb" d="M80 180 L 220 180 L 220 120 L 80 150 Z"/><circle class="f-gelb-weich" cx="130" cy="164" r="7"/><circle class="f-gelb-weich" cx="180" cy="150" r="9"/>'
    };
    function bild(gefaerbt) {
      var s = '<ellipse class="s f-weiss" cx="150" cy="160" rx="130" ry="44"/>' + FORMEN[probe];
      if (gefaerbt === true) s += '<ellipse cx="150" cy="138" rx="34" ry="22" style="fill:#1f2a5c" opacity=".88"/>';
      else if (gefaerbt === false) s += '<ellipse cx="150" cy="138" rx="26" ry="16" class="f-braun" opacity=".85"/>';
      else s += '<rect class="s f-weiss" x="138" y="10" width="24" height="44" rx="4"/><path class="s f-braun" d="M150 54 c 6 10, 8 14, 0 20 c -8 -6, -6 -10, 0 -20 Z"/>';
      $("st-bild").innerHTML = s;
    }
    var proben = box.querySelectorAll("button[data-probe]"), vk = box.querySelectorAll("#st-vermutung button"), tropfen = $("st-tropfen");
    proben.forEach(function (b) {
      b.addEventListener("click", function () {
        proben.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); });
        probe = b.getAttribute("data-probe"); vermutung = null;
        vk.forEach(function (k) { k.setAttribute("aria-pressed", "false"); });
        $("st-vermutung").hidden = false; tropfen.disabled = false;
        $("st-frage").textContent = "Deine Vermutung: Enthält " + D[probe].name + " Stärke?";
        $("st-ergebnis").textContent = ""; bild(null);
      });
    });
    vk.forEach(function (b) { b.addEventListener("click", function () { vk.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); }); vermutung = b.getAttribute("data-v") === "ja"; }); });
    tropfen.addEventListener("click", function () {
      var d = D[probe]; bild(d.staerke);
      var e = d.staerke ? "Die Stelle färbt sich blauschwarz: " + d.name + " enthält Stärke. " : "Die Lösung bleibt braun: " + d.name + " enthält keine oder kaum Stärke. ";
      if (vermutung !== null) e += vermutung === d.staerke ? "Deine Vermutung war richtig. " : "Deine Vermutung war falsch. ";
      $("st-ergebnis").textContent = e + d.text;
      getestet[probe] = { staerke: d.staerke, richtig: vermutung === null ? null : vermutung === d.staerke };
      tabelle();
    });
    function tabelle() {
      var t = '<div class="tabelle-scroll"><table><thead><tr><th>Probe</th><th>Ergebnis</th><th>Vermutung</th></tr></thead><tbody>';
      Object.keys(getestet).forEach(function (k) { var g = getestet[k]; t += "<tr><th>" + D[k].name + "</th><td>" + (g.staerke ? "blauschwarz: Stärke" : "braun: keine Stärke") + "</td><td>" + (g.richtig === null ? "keine" : g.richtig ? "✓ richtig" : "✗ falsch") + "</td></tr>"; });
      $("st-tabelle").innerHTML = t + "</tbody></table></div>";
    }
  }

  function start() { zuechtung(); staerke(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
