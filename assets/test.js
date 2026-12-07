/* Übungstest: Prüfen erst, wenn alle Teile vollständig bearbeitet sind. Keine Datenspeicherung. */
(function () {
  "use strict";
  function start() {
    var test = document.querySelector(".test-modus"); if (!test) return;
    var teile = Array.prototype.slice.call(test.querySelectorAll(".test-teil"));
    var knopf = document.getElementById("test-abgeben"), hinweis = document.getElementById("test-hinweis"), ergebnis = document.getElementById("test-ergebnis");
    function pruefKnopf(t) { return Array.prototype.find.call(t.querySelectorAll(".uebung button"), function (b) { return b.textContent === "Prüfen"; }); }
    function offeneTeile() { return teile.filter(function (t) { var p = pruefKnopf(t); return !p || p.disabled; }); }
    function stand() {
      if (test.classList.contains("abgegeben")) return;
      var offen = offeneTeile();
      knopf.disabled = offen.length > 0;
      hinweis.textContent = offen.length
        ? "Du kannst den Test erst auswerten, wenn alle Teile vollständig bearbeitet sind. Noch offen: " +
          offen.map(function (t) { return "Teil " + (teile.indexOf(t) + 1); }).join(", ") + "."
        : "Alles bearbeitet. Du kannst den Test jetzt auswerten.";
    }
    ["input", "change", "click"].forEach(function (ev) { test.addEventListener(ev, function () { setTimeout(stand, 0); }); });
    knopf.addEventListener("click", function () {
      if (offeneTeile().length) return;
      var punkte = 0, gesamt = 0;
      teile.forEach(function (t) {
        pruefKnopf(t).click();
        var m = (t.querySelector(".rueckmeldung").textContent || "").match(/(\d+)\s+von\s+(\d+)/);
        if (m) { punkte += +m[1]; gesamt += +m[2]; }
        // Antworten sperren
        t.querySelectorAll(".uebung input, .uebung select, .uebung .wahl button").forEach(function (e) { e.disabled = true; });
      });
      test.classList.add("abgegeben");
      knopf.hidden = true;
      hinweis.textContent = "";
      var anteil = gesamt ? punkte / gesamt : 0;
      ergebnis.innerHTML = "";
      var s = document.createElement("strong"); s.textContent = "Ergebnis: " + punkte + " von " + gesamt + " Punkten. ";
      ergebnis.appendChild(s);
      ergebnis.appendChild(document.createTextNode(anteil >= 0.9 ? "Super, du bist gut vorbereitet!" : anteil >= 0.6 ? "Schon gut! Schau dir die rot markierten Antworten noch einmal an." : "Lies die Lerntexte noch einmal und übe die rot markierten Themen."));
      ergebnis.hidden = false;
      ergebnis.scrollIntoView({ behavior: "smooth", block: "center" });
    });
    document.getElementById("test-neu").addEventListener("click", function () { location.reload(); });
    stand();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { setTimeout(start, 0); }); else setTimeout(start, 0);
})();
