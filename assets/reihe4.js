/* Modelle der Reihe 4: Blütenpflanzen. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }

  /* ---------------------------------------------------------- Blüte erkunden (wie „Skelett erkunden“) */
  function bluete() {
    var box = $("sk"); if (!box) return;
    var info = {};
    document.querySelectorAll(".sk-liste li[data-teil]").forEach(function (li) {
      info[li.getAttribute("data-teil")] = { name: li.querySelector("strong").textContent, text: li.textContent.replace(/^[^:]*:\s*/, "") };
    });
    var teile = box.querySelectorAll(".sk-teil"), titel = $("sk-titel"), erkl = $("sk-erkl"), stand = $("sk-stand");
    var modus = "erkunden", reihe = [], pos = 0, fehler = 0;
    function leeren() { teile.forEach(function (t) { t.classList.remove("aktiv", "richtig", "falsch"); }); }
    function mischen(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    function frage() {
      if (pos >= reihe.length) {
        titel.textContent = "Geschafft!";
        erkl.textContent = "Du hast alle " + reihe.length + " Blütenteile gefunden" + (fehler ? " und dich dabei " + fehler + "-mal vertippt." : ", ohne einen einzigen Fehler. Stark!");
        stand.textContent = "Klicke noch einmal auf „Suchspiel“, um neu zu starten."; return;
      }
      titel.textContent = "Finde: " + info[reihe[pos]].name;
      erkl.textContent = "Tippe in der Blüte auf den passenden Teil.";
      stand.textContent = "Teil " + (pos + 1) + " von " + reihe.length + " · Fehler: " + fehler;
    }
    function start(m) {
      modus = m; leeren();
      if (m === "suchen") { reihe = mischen(Object.keys(info)); pos = 0; fehler = 0; frage(); }
      else { titel.textContent = "Tippe auf einen Blütenteil"; erkl.textContent = "Dann siehst du hier seinen Namen und seine Aufgabe."; stand.textContent = ""; }
    }
    function waehle(t) {
      var k = t.getAttribute("data-teil");
      if (modus === "erkunden") { leeren(); t.classList.add("aktiv"); titel.textContent = info[k].name; erkl.textContent = info[k].text; return; }
      if (pos >= reihe.length) return;
      if (k === reihe[pos]) { t.classList.remove("falsch"); t.classList.add("richtig"); pos++; frage(); }
      else if (!t.classList.contains("richtig")) {
        fehler++; t.classList.add("falsch");
        stand.textContent = "Das war: " + info[k].name + ". Versuch es noch einmal. · Fehler: " + fehler;
        setTimeout(function () { t.classList.remove("falsch"); }, 900);
      }
    }
    teile.forEach(function (t) {
      t.addEventListener("click", function () { waehle(t); });
      t.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); waehle(t); } });
    });
    var knoepfe = box.querySelectorAll(".wahl button[data-modus]");
    knoepfe.forEach(function (b) { b.addEventListener("click", function () { knoepfe.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); }); start(b.getAttribute("data-modus")); }); });
  }

  /* ---------------------------------------------------------- Keimungsversuch */
  function keimung() {
    var box = $("kv"); if (!box) return;
    var cb = { wasser: $("kv-wasser"), waerme: $("kv-waerme"), luft: $("kv-luft"), licht: $("kv-licht") };
    var bild = $("kv-bild"), tagR = $("kv-tag"), text = $("kv-text"), versuch = null, nr = 0;

    function ort(b) {
      if (!b.luft) return "Die Samen liegen ganz unter abgekochtem Wasser" + (b.waerme ? "" : " im Kühlschrank") + (b.licht ? "." : " im Dunkeln.");
      if (!b.waerme) return b.licht ? "Die Schale steht draußen bei 4 °C im Licht (zum Beispiel an einem kalten Fenster)." : "Die Schale steht im dunklen Kühlschrank bei 4 °C.";
      return "Die Schale steht bei 20 °C " + (b.licht ? "am hellen Fenster." : "in einem dunklen Schrank.") + (b.wasser ? " Die Watte wird feucht gehalten." : " Die Watte bleibt trocken.");
    }
    function lesen() { var b = {}; for (var k in cb) b[k] = cb[k].checked; if (!b.luft) b.wasser = true; return b; }
    function zeigeOrt() { $("kv-ort").textContent = ort(lesen()); cb.wasser.disabled = !cb.luft.checked; if (!cb.luft.checked) cb.wasser.checked = true; }

    function pflanze(x, tag, b, keimt) {
      var s = "", boden = 230;
      var gelb = keimt && !b.licht && tag >= 4;
      var stiel = gelb ? "k-bernstein" : "k-gruen";
      if (!keimt || tag < 1 || !b.wasser) {
        var gequollen = b.wasser && tag >= 1;
        var faul = !b.luft && tag >= 6;
        s += '<ellipse class="s ' + (faul ? "f-braun" : "f-sand") + '" cx="' + x + '" cy="' + (boden - 8) + '" rx="' + (gequollen ? 20 : 15) + '" ry="' + (gequollen ? 13 : 10) + '"/>';
        return s;
      }
      // Keimwurzel
      var wl = Math.min(52, tag * 12);
      s += '<path class="s2 k-bernstein" fill="none" stroke-width="3" d="M' + x + ' ' + (boden - 6) + ' C ' + x + ' ' + (boden + wl * 0.5) + ', ' + (x - 4) + ' ' + (boden + wl * 0.8) + ', ' + (x - 2) + ' ' + (boden + wl) + '"/>';
      if (tag < 3) { s += '<ellipse class="s f-sand" cx="' + x + '" cy="' + (boden - 10) + '" rx="20" ry="13"/>'; return s; }
      if (tag < 5) {
        s += '<path class="' + stiel + '" stroke-width="5" fill="none" d="M' + x + ' ' + boden + ' C ' + x + ' ' + (boden - 30) + ', ' + (x + 18) + ' ' + (boden - 40) + ', ' + (x + 18) + ' ' + (boden - 22) + '"/>';
        s += '<ellipse class="s f-gelb-weich" cx="' + (x + 18) + '" cy="' + (boden - 18) + '" rx="12" ry="9"/>'; return s;
      }
      var h = gelb ? Math.min(200, 60 + (tag - 4) * 26) : Math.min(140, 40 + (tag - 4) * 18);
      var top = boden - h, blattS = gelb ? 0.35 : Math.min(1.0, 0.45 + (tag - 5) * 0.12);
      s += '<path class="' + stiel + '" stroke-width="' + (gelb ? 3 : 5) + '" fill="none" d="M' + x + ' ' + boden + ' V ' + top + '"/>';
      s += '<ellipse class="s f-gelb-weich" cx="' + (x - 12) + '" cy="' + (boden - 26) + '" rx="' + Math.max(5, 12 - (tag - 5)) + '" ry="7"/><ellipse class="s f-gelb-weich" cx="' + (x + 12) + '" cy="' + (boden - 26) + '" rx="' + Math.max(5, 12 - (tag - 5)) + '" ry="7"/>';
      var fill = gelb ? "f-gelb" : "f-gruen";
      s += '<path class="s ' + fill + '" transform="translate(' + (x - 4) + ' ' + top + ') rotate(-60) scale(' + blattS + ')" d="M0 30 C -22 10, -20 -20, 0 -34 C 20 -20, 22 10, 0 30 Z"/>';
      s += '<path class="s ' + fill + '" transform="translate(' + (x + 4) + ' ' + top + ') rotate(60) scale(' + blattS + ')" d="M0 30 C -22 10, -20 -20, 0 -34 C 20 -20, 22 10, 0 30 Z"/>';
      return s;
    }
    function zeichnen() {
      if (!versuch) { bild.innerHTML = ""; return; }
      var b = versuch.b, tag = +tagR.value, keimt = b.wasser && b.waerme && b.luft;
      $("kv-tag-t").textContent = tag;
      var s = "";
      if (!b.licht) s += '<rect x="0" y="0" width="640" height="320" style="fill:var(--tinte)" opacity=".18"/>';
      if (!b.luft) {
        s += '<path class="s f-blau-weich" d="M200 40 V 290 Q 200 306 216 306 H 424 Q 440 306 440 290 V 40"/><path class="f-blau" opacity=".45" d="M202 60 V 290 Q 202 304 216 304 H 424 Q 438 304 438 290 V 60 Z"/>';
        s += '<g transform="translate(0 70)">' + pflanze(260, tag, b, false) + pflanze(320, tag, b, false) + pflanze(380, tag, b, false) + '</g>';
      } else {
        s += '<rect class="s ' + (b.wasser ? "f-blau-weich" : "f-weiss") + '" x="150" y="226" width="340" height="18" rx="6"/>';
        s += '<path class="s f-weiss" d="M140 230 H 500 L 488 290 H 152 Z"/>';
        s += pflanze(230, tag, b, keimt) + pflanze(320, tag, b, keimt) + pflanze(410, tag, b, keimt);
      }
      if (b.licht) s += '<g>' + '<circle class="s f-gelb" cx="580" cy="50" r="22"/></g>';
      if (!b.waerme) s += '<text class="h" x="40" y="60" style="font-size:28px">❄ 4 °C</text>';
      bild.innerHTML = s;

      var t;
      if (tag === 0) t = "Tag 0: Die Samen sind ausgelegt.";
      else if (!b.wasser) t = "Die Samen bleiben trocken und hart. Ohne Wasser können sie nicht quellen und keimen nicht.";
      else if (!b.luft) t = tag < 6 ? "Die Samen quellen unter Wasser auf, keimen aber nicht. Ihnen fehlt der Sauerstoff aus der Luft." : "Die Samen keimen nicht und beginnen zu faulen. Ohne Luft können sie nicht keimen.";
      else if (!b.waerme) t = "Die Samen haben Wasser aufgenommen und sind gequollen. Bei 4 °C keimen sie aber nicht. Es ist zu kalt.";
      else if (tag < 3) t = "Die Samen sind gequollen, die Samenschale ist aufgeplatzt. Die Keimwurzel wächst nach unten.";
      else if (tag < 5) t = "Der Stängel schiebt sich als Bogen nach oben und zieht die Keimblätter mit.";
      else if (b.licht) t = "Die jungen Pflanzen entfalten grüne Laubblätter. Mit Licht stellen sie jetzt selbst Nährstoffe her. Die Keimblätter schrumpfen.";
      else t = "Die Samen sind gekeimt, obwohl es dunkel ist. Die Pflänzchen wachsen aber lang, dünn und blassgelb in die Höhe und suchen nach Licht. Ohne Licht können sie keine Nährstoffe herstellen und sterben, wenn der Vorrat in den Keimblättern aufgebraucht ist.";
      text.textContent = t;
    }
    $("kv-start").addEventListener("click", function () {
      var b = lesen(); nr++;
      versuch = { b: b }; tagR.disabled = false; tagR.value = 0; zeichnen();
      var keimt = b.wasser && b.waerme && b.luft;
      var ergebnis = keimt ? (b.licht ? "keimt, wächst grün" : "keimt, wächst lang und gelb") : "keimt nicht";
      var prot = $("kv-protokoll");
      var tab = prot.querySelector("table");
      if (!tab) {
        prot.appendChild(el("h3", {}, "Dein Versuchsprotokoll"));
        var w = el("div", { class: "tabelle-scroll" }); tab = el("table");
        tab.innerHTML = "<thead><tr><th>Versuch</th><th>Wasser</th><th>Wärme</th><th>Luft</th><th>Licht</th><th>Ergebnis</th></tr></thead><tbody></tbody>";
        w.appendChild(tab); prot.appendChild(w);
      }
      var tr = el("tr"); tr.appendChild(el("th", {}, String(nr)));
      ["wasser", "waerme", "luft", "licht"].forEach(function (k) { tr.appendChild(el("td", {}, b[k] ? "ja" : "nein")); });
      tr.appendChild(el("td", {}, ergebnis + " (nach 10 Tagen)"));
      tab.querySelector("tbody").appendChild(tr);
      text.textContent = "Der Versuch läuft. Schiebe den Regler, um Tag für Tag zu beobachten.";
    });
    tagR.addEventListener("input", zeichnen);
    for (var k in cb) cb[k].addEventListener("change", function () { zeigeOrt(); });
    zeigeOrt();
  }

  function start() { bluete(); keimung(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
