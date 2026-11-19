/* Modelle der Reihe 2: Haustiere und Nutztiere. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function daten(id) { var s = $(id); return s ? JSON.parse(s.textContent) : null; }
  function el(tag, attrs, text) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }

  /* ---------------------------------------------------------- Körpersprache */
  function koerpersprache() {
    var box = $("ks"); if (!box) return;
    var stand = { ohren: "auf", schwanz: "hoch", maul: "zu", koerper: "normal" };
    function deuten(s) {
      var angst = (s.ohren === "angelegt") + (s.schwanz === "eingeklemmt") + (s.koerper === "geduckt");
      var drohung = (s.maul === "zaehne") + (s.koerper === "gestraeubt");
      if (drohung && angst) return ["Ängstlich, aber bereit sich zu wehren",
        "Der Hund hat Angst und droht gleichzeitig. Er fühlt sich in die Enge getrieben und könnte zubeißen, um sich zu verteidigen.",
        "Sofort ruhig zurückziehen, nicht anstarren, nicht wegrennen. Dem Hund einen Fluchtweg lassen."];
      if (drohung) return ["Drohend",
        "Der Hund zeigt deutlich: Bis hierher und nicht weiter! Gesträubtes Fell und gezeigte Zähne sind Warnsignale.",
        "Stehen bleiben, nicht in die Augen starren, langsam seitlich zurückgehen. Nicht rennen und nicht schreien."];
      if (angst >= 2) return ["Ängstlich",
        "Der Hund macht sich klein und möchte nicht beachtet werden. Er ist unsicher und hat Angst.",
        "Abstand halten und den Hund nicht bedrängen. Nicht streicheln, auch wenn er niedlich aussieht."];
      if (angst === 1) return ["Unsicher",
        "Ein Signal zeigt Unsicherheit. Der Hund ist nicht ganz entspannt und beobachtet die Lage.",
        "Ruhig bleiben und dem Hund Zeit lassen. Erst die Besitzer fragen, bevor du dich näherst."];
      if (s.maul === "offen" && s.schwanz === "hoch") return ["Freundlich und verspielt",
        "Lockeres, offenes Maul und wedelnder Schwanz: Der Hund ist gut gelaunt und vielleicht zum Spielen aufgelegt.",
        "Trotzdem zuerst die Besitzer fragen. Dann den Hund an der Hand schnuppern lassen."];
      if (s.schwanz === "hoch") return ["Aufmerksam und aufgeregt",
        "Der hoch getragene Schwanz zeigt, dass der Hund wach und angespannt ist. Wedeln heißt nicht immer Freude.",
        "Abwarten und die übrigen Signale beobachten."];
      return ["Entspannt", "Der Hund ist ruhig und gelassen. Er fühlt sich wohl.", "Ein entspannter Hund ist ein guter Moment, um die Besitzer zu fragen, ob man ihn streicheln darf."];
    }
    function zeigen() {
      var key = [stand.ohren, stand.schwanz, stand.maul, stand.koerper].join("-");
      var t = box.parentNode.querySelector('#ks-vorlagen template[data-pose="' + key + '"]');
      $("ks-bild").innerHTML = t ? t.content.querySelector("svg").innerHTML : "";
      var d = deuten(stand);
      $("ks-titel").textContent = d[0]; $("ks-text").textContent = d[1]; $("ks-tipp").textContent = "So verhältst du dich: " + d[2];
    }
    ["ohren", "schwanz", "maul", "koerper"].forEach(function (teil) {
      var knoepfe = box.querySelectorAll("button[data-" + teil + "]");
      knoepfe.forEach(function (b) {
        b.addEventListener("click", function () {
          knoepfe.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); });
          stand[teil] = b.getAttribute("data-" + teil); zeigen();
        });
      });
    });
    zeigen();
  }

  /* ---------------------------------------------------------- Gebisse */
  function gebiss() {
    var box = $("gb"), D = daten("gb-daten"); if (!box || !D) return;
    var gesehen = {}, zonen = box.querySelectorAll(".gb-zone");
    function waehle(z) {
      var k = z.getAttribute("data-zone"), d = D[k];
      zonen.forEach(function (x) { x.classList.toggle("aktiv", x === z); });
      z.classList.add("gesehen"); gesehen[k] = true;
      $("gb-titel").textContent = d.name + " (" + d.tier + ")"; $("gb-text").textContent = d.text;
      var n = Object.keys(gesehen).length, ges = Object.keys(D).length;
      $("gb-stand").textContent = "Erkundet: " + n + " von " + ges + (n === ges ? ". Alles entdeckt!" : "");
    }
    zonen.forEach(function (z) {
      z.addEventListener("click", function () { waehle(z); });
      z.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); waehle(z); } });
    });
  }

  /* ---------------------------------------------------------- Eiercode */
  function eiercode() {
    var box = $("ec"), L = daten("ec-daten"); if (!box || !L) return;
    var HALTUNG = {
      "0": ["Ökologische Haltung (Bio)", "Die Hühner haben im Stall am meisten Platz, Auslauf ins Freie und bekommen Biofutter."],
      "1": ["Freilandhaltung", "Die Hühner leben im Stall und können tagsüber auf eine Wiese."],
      "2": ["Bodenhaltung", "Die Hühner leben in einem großen Stall mit Einstreu, kommen aber nicht ins Freie."],
      "3": ["Käfighaltung", "Die Hühner leben in Käfigen mit wenig Platz. In Deutschland ist das inzwischen weitgehend verboten, in anderen Ländern aber noch erlaubt."]
    };
    var erg = $("ec-ergebnis"), feld = $("ec-feld");
    function zeile(t, b) { var p = el("p"); p.appendChild(el("strong", {}, t + " ")); p.appendChild(document.createTextNode(b)); return p; }
    function pruefen(code) {
      erg.innerHTML = "";
      var c = code.toUpperCase().replace(/\s+/g, "").replace(/[–—]/g, "-");
      var m = c.match(/^([0-3])-?([A-Z]{2})-?(\d{4,8})$/);
      if (!m) {
        erg.appendChild(el("p", { class: "rueckmeldung schlecht" }, "Dieser Code ist nicht richtig aufgebaut. Ein Eiercode beginnt mit einer Ziffer von 0 bis 3, dann folgen ein Länderkürzel aus zwei Buchstaben und die Betriebsnummer, zum Beispiel 1-DE-0512341."));
        return;
      }
      var h = HALTUNG[m[1]];
      erg.appendChild(el("h3", {}, m[1] + "-" + m[2] + "-" + m[3]));
      erg.appendChild(zeile(m[1] + " =", h[0] + ". " + h[1]));
      erg.appendChild(zeile(m[2] + " =", L[m[2]] ? "Das Ei kommt aus " + L[m[2]] + "." : "Länderkürzel " + m[2] + ". Dieses Land kennt der Detektiv nicht."));
      erg.appendChild(zeile(m[3] + " =", "Nummer des Betriebs und des Stalls. So lässt sich jedes Ei bis zum Hof zurückverfolgen."));
    }
    $("ec-form").addEventListener("submit", function (e) { e.preventDefault(); pruefen(feld.value); });
    var knoepfe = box.querySelectorAll("button[data-code]");
    knoepfe.forEach(function (b) {
      b.addEventListener("click", function () {
        knoepfe.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); });
        feld.value = b.getAttribute("data-code"); pruefen(feld.value);
      });
    });
  }

  function start() { koerpersprache(); gebiss(); eiercode(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
