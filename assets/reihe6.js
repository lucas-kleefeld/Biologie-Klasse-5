/* Modelle der Reihe 6: Lebensraum und Naturschutz. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }

  /* ---------------------------------------------------------- Nahrungsnetz */
  function netz() {
    var box = $("nn"), datenEl = $("nn-daten"); if (!box || !datenEl) return;
    var D = JSON.parse(datenEl.textContent), arten = D.arten, fressen = D.fressen;
    var weg = {};
    var gruppen = box.querySelectorAll(".nn-art"), pfeile = box.querySelectorAll(".nn-pfeil");

    function liste(keys) { return keys.map(function (k) { return arten[k].name; }).join(", "); }

    function auswerten() {
      // Lebt eine Art noch? Pflanzen leben, solange sie nicht entfernt sind.
      // Tiere brauchen mindestens eine lebende Nahrung (rechnet Kettenreaktionen durch).
      var lebt = {}, k, geaendert = true;
      for (k in arten) lebt[k] = !weg[k];
      while (geaendert) {
        geaendert = false;
        for (k in fressen) {
          if (!lebt[k]) continue;
          var hat = fressen[k].some(function (n) { return lebt[n]; });
          if (!hat) { lebt[k] = false; geaendert = true; }
        }
      }
      var status = {}, hunger = [], knapp = [], mehr = [];
      for (k in arten) {
        if (weg[k]) { status[k] = "weg"; continue; }
        if (!lebt[k]) { status[k] = "hunger"; hunger.push(k); continue; }
        var verlorenNahrung = (fressen[k] || []).some(function (n) { return !lebt[n]; });
        var feinde = Object.keys(fressen).filter(function (f) { return fressen[f].indexOf(k) >= 0; });
        var verlorenFeind = feinde.some(function (f) { return !lebt[f]; });
        if (verlorenNahrung) { status[k] = "knapp"; knapp.push(k); }
        else if (verlorenFeind) { status[k] = "mehr"; mehr.push(k); }
        else status[k] = "";
      }
      gruppen.forEach(function (g) {
        var a = g.getAttribute("data-art");
        g.setAttribute("class", "nn-art" + (status[a] ? " " + status[a] : ""));
        g.setAttribute("aria-pressed", weg[a] ? "true" : "false");
        g.setAttribute("aria-label", arten[a].name + (weg[a] ? " (entfernt, zum Zurückholen klicken)" : ""));
      });
      pfeile.forEach(function (p) {
        var aus = !lebt[p.getAttribute("data-von")] || !lebt[p.getAttribute("data-zu")];
        p.setAttribute("class", "nn-pfeil" + (aus ? " aus" : ""));
      });
      var entfernt = Object.keys(weg);
      var t = $("nn-text");
      if (!entfernt.length) { t.innerHTML = "<p>Klicke eine Art an, um sie aus dem Netz zu entfernen. Ein zweiter Klick holt sie zurück.</p>"; return; }
      var s = "<p><strong>Entfernt:</strong> " + liste(entfernt) + "</p>";
      if (hunger.length) s += "<p><strong>Verschwindet, weil keine Nahrung mehr da ist:</strong> " + liste(hunger) + "</p>";
      if (knapp.length) s += "<p><strong>Hat weniger Nahrung und wird seltener:</strong> " + liste(knapp) + "</p>";
      if (mehr.length) s += "<p><strong>Wird weniger gefressen und kann häufiger werden:</strong> " + liste(mehr) + "</p>";
      if (!hunger.length && !knapp.length && !mehr.length) s += "<p>Keine andere Art ist direkt betroffen.</p>";
      t.innerHTML = s;
    }
    function umschalten(g) {
      var a = g.getAttribute("data-art");
      if (weg[a]) delete weg[a]; else weg[a] = true;
      auswerten();
    }
    gruppen.forEach(function (g) {
      g.addEventListener("click", function () { umschalten(g); });
      g.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); umschalten(g); } });
    });
    $("nn-neu").addEventListener("click", function () { weg = {}; auswerten(); });
    auswerten();
  }

  /* ---------------------------------------------------------- Mähen */
  var MAEH = [
    // [Beschriftung, Blütenpflanzen, Insekten, Grashöhe, Erklärung]
    ["nie", 11, 45, 150, "Ohne Mähen wachsen hohe Gräser, Brennnesseln und erste Büsche. Sie nehmen den kleinen Blütenpflanzen das Licht. Nach einigen Jahren entsteht ein Gebüsch."],
    ["1-mal", 28, 95, 120, "Eine Mahd im Spätsommer: Die meisten Pflanzen haben schon geblüht und Samen gebildet. Viele Arten können wachsen."],
    ["2-mal", 32, 100, 105, "Zweimal im Jahr gemäht: So wird eine typische Blumenwiese gepflegt. Hier wachsen die meisten verschiedenen Blütenpflanzen."],
    ["3-mal", 24, 80, 90, "Dreimal gemäht: Manche Pflanzen schaffen es nicht mehr, rechtzeitig zu blühen und Samen zu bilden."],
    ["4-mal", 17, 58, 72, "Viermal gemäht: Es überleben vor allem Pflanzen, die schnell nachwachsen."],
    ["6-mal", 10, 34, 55, "Sechsmal gemäht: Nur noch wenige Blüten. Viele Insekten finden kaum Nahrung."],
    ["10-mal", 6, 18, 38, "Zehnmal gemäht: Die Wiese wird zum Rasen. Es wachsen vor allem Gräser, Gänseblümchen und Klee."],
    ["alle 2 Wochen", 4, 10, 26, "Alle zwei Wochen gemäht: Ein typischer Rasen. Kaum eine Pflanze kommt zum Blühen."],
    ["jede Woche", 3, 6, 18, "Jede Woche gemäht: Ein Zierrasen. Für Insekten ist er fast so leer wie ein Parkplatz."]
  ];
  var FARBEN = ["f-gelb", "f-blau", "f-rosa", "f-violett", "f-orange", "f-rosa-tief"];

  function zufall(seed) { var x = seed; return function () { x = (x * 9301 + 49297) % 233280; return x / 233280; }; }

  function blumeSvg(x, y, r, farbe) {
    var s = "";
    for (var i = 0; i < 5; i++) {
      var w = i * 72 * Math.PI / 180;
      s += '<circle class="s2 ' + farbe + '" cx="' + (x + Math.cos(w) * r).toFixed(1) + '" cy="' + (y + Math.sin(w) * r).toFixed(1) + '" r="' + (r * 0.75).toFixed(1) + '"/>';
    }
    return s + '<circle class="s2 f-gelb" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (r * 0.6).toFixed(1) + '"/>';
  }

  function maehen() {
    var box = $("mw"); if (!box) return;
    var regler = $("mw-m"), streifen = $("mw-streifen");

    function zeichnen(m, mitStreifen) {
      var d = MAEH[m], rnd = zufall(7), boden = 230, s = "";
      var breite = mitStreifen && m >= 2 ? 500 : 640;
      s += '<rect class="f-braun" x="0" y="' + boden + '" width="640" height="30"/>';
      // Gras
      for (var x = 6; x < breite; x += 9) {
        var h = d[3] * (0.75 + rnd() * 0.5);
        s += '<path class="k-gruen" stroke-width="2.4" fill="none" d="M' + x + ' ' + boden + ' q ' + (rnd() * 8 - 4).toFixed(1) + ' ' + (-h / 2).toFixed(0) + ' ' + (rnd() * 10 - 5).toFixed(1) + ' ' + (-h).toFixed(0) + '"/>';
      }
      // Blüten: Anzahl hängt von der Artenzahl ab
      var n = Math.round(d[1] * 1.1);
      for (var i = 0; i < n; i++) {
        var fx = 14 + rnd() * (breite - 28), fh = d[3] * (0.6 + rnd() * 0.5);
        s += '<path class="k-gruen" stroke-width="2" fill="none" d="M' + fx.toFixed(0) + ' ' + boden + ' V ' + (boden - fh).toFixed(0) + '"/>';
        s += blumeSvg(fx, boden - fh, Math.max(3, Math.min(7, fh / 16)), FARBEN[i % FARBEN.length]);
      }
      // Büsche bei "nie": wachsen über das Gras
      if (m === 0) {
        [110, 330, 540].forEach(function (bx) {
          s += '<path class="s f-braun" d="M' + (bx - 6) + ' ' + boden + ' V ' + (boden - 50) + ' H ' + (bx + 6) + ' V ' + boden + ' Z"/>';
          [[-38, -70, 38], [0, -105, 46], [38, -72, 38], [-14, -60, 32], [18, -58, 32]].forEach(function (c) {
            s += '<circle class="s f-gruen" cx="' + (bx + c[0]) + '" cy="' + (boden + c[1]) + '" r="' + c[2] + '"/>';
          });
        });
      }
      // Blühstreifen
      if (mitStreifen && m >= 2) {
        s += '<rect class="s2" fill="none" stroke-dasharray="6 5" x="502" y="' + (boden - 150) + '" width="134" height="150" rx="8"/>';
        for (var j = 0; j < 22; j++) {
          var sx = 512 + rnd() * 114, sh = 70 + rnd() * 60;
          s += '<path class="k-gruen" stroke-width="2" fill="none" d="M' + sx.toFixed(0) + ' ' + boden + ' V ' + (boden - sh).toFixed(0) + '"/>';
          s += blumeSvg(sx, boden - sh, 6, FARBEN[j % FARBEN.length]);
        }
        s += '<text class="hk" x="569" y="' + (boden - 158) + '" text-anchor="middle">Blühstreifen</text>';
      }
      // Insekten als kleine Bienen
      var ins = Math.round(werte(m, mitStreifen)[1] / 6);
      for (var b = 0; b < ins; b++) {
        var bx2 = 12 + rnd() * 616, by = 20 + rnd() * (boden - 60 - Math.min(80, d[3] * 0.3));
        s += '<g transform="translate(' + bx2.toFixed(0) + ' ' + by.toFixed(0) + ')"><ellipse class="s2 f-weiss" cx="-2" cy="-5" rx="4" ry="3"/><ellipse class="s2 f-gelb" cx="0" cy="0" rx="6" ry="4"/></g>';
      }
      $("mw-bild").innerHTML = s;
    }
    function werte(m, mitStreifen) {
      var d = MAEH[m], arten = d[1], ins = d[2];
      if (mitStreifen && m >= 2) { arten = Math.min(34, arten + 8); ins = Math.min(100, Math.round(ins * 1.6 + 12)); }
      return [arten, ins];
    }
    function zeigen() {
      var m = +regler.value, st = streifen.checked, d = MAEH[m], w = werte(m, st);
      $("mw-m-t").textContent = d[0];
      $("mw-w1").textContent = w[0];
      $("mw-w2").textContent = w[1] + " %";
      $("mw-b1").style.width = (w[0] / 34 * 100).toFixed(0) + "%";
      $("mw-b2").style.width = w[1] + "%";
      var t = d[4];
      if (st && m >= 2) t += " Der Blühstreifen bleibt stehen. Dort finden Insekten auch nach dem Mähen Nahrung und Verstecke, und Pflanzen können Samen bilden.";
      else if (st) t += " Bei so seltenem Mähen bringt ein Blühstreifen kaum etwas, denn die Wiese wird ohnehin fast nie gemäht.";
      $("mw-text").textContent = t;
      regler.setAttribute("aria-valuetext", d[0]);
      zeichnen(m, st);
    }
    regler.addEventListener("input", zeigen);
    streifen.addEventListener("change", zeigen);
    zeigen();
  }

  function start() { netz(); maehen(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
