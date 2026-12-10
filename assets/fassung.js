// Umschalten zwischen ausführlicher Fassung und einfacher Sprache (Infotexte)
(function () {
  var knoepfe = document.querySelectorAll(".fassung-wahl [data-fassung]");
  var teile = document.querySelectorAll(".fassung[data-fassung]");
  if (!knoepfe.length) return;
  function zeige(name) {
    teile.forEach(function (t) { t.hidden = t.dataset.fassung !== name; });
    knoepfe.forEach(function (k) { k.setAttribute("aria-pressed", k.dataset.fassung === name ? "true" : "false"); });
    try { localStorage.setItem("bio5-fassung", name); } catch (e) {}
  }
  knoepfe.forEach(function (k) { k.addEventListener("click", function () { zeige(k.dataset.fassung); }); });
  var start = "ausfuehrlich";
  try { start = localStorage.getItem("bio5-fassung") || start; } catch (e) {}
  if (start !== "einfach") start = "ausfuehrlich";
  zeige(start);
})();
