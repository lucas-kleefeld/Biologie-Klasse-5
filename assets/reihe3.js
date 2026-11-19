/* Modelle der Reihe 3: Wirbeltiere in ihren Lebensräumen. Ohne Datenspeicherung. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }

  /* ---------------------------------------------------------- Schwimmblase */
  function schwimmblase() {
    var box = $("sb"); if (!box) return;
    var regler = $("sb-gas"), fisch = $("sb-fisch"), blase = $("sb-blase"), pf = $("sb-pfeil");
    var y = 190, x = 330, zeit = 0, still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    function text() {
      var g = +regler.value, t;
      $("sb-gas-t").textContent = g < 40 ? "wenig" : g > 60 ? "viel" : "mittel";
      if (g > 60) t = "Die Schwimmblase ist prall gefüllt. Der Fisch ist jetzt leichter als das Wasser, das er verdrängt: Er steigt nach oben.";
      else if (g < 40) t = "Die Schwimmblase ist fast leer. Der Fisch ist schwerer als das Wasser: Er sinkt nach unten.";
      else t = "Die Gasmenge passt genau. Der Fisch ist so schwer wie das Wasser, das er verdrängt: Er schwebt, ohne sich anzustrengen.";
      $("sb-text").textContent = t;
      blase.setAttribute("rx", (18 + g * 0.34).toFixed(1)); blase.setAttribute("ry", (5 + g * 0.14).toFixed(1));
    }
    function schritt() {
      var g = +regler.value, v = (g - 50) / 50;
      if (Math.abs(v) < 0.2) v = 0;
      y = Math.max(78, Math.min(282, y - v * 1.6));
      zeit += 0.04;
      var wackel = still ? 0 : Math.sin(zeit) * 3;
      fisch.setAttribute("transform", "translate(" + x + " " + (y + wackel).toFixed(1) + ")");
      pf.innerHTML = v === 0 || (v > 0 && y <= 78) || (v < 0 && y >= 282) ? "" :
        '<path class="s k-koralle" fill="none" d="M560 ' + (y + (v > 0 ? 30 : -30)) + ' V ' + (y + (v > 0 ? -30 : 30)) + ' m -10 ' + (v > 0 ? 12 : -12) + ' l 10 ' + (v > 0 ? -12 : 12) + ' l 10 ' + (v > 0 ? 12 : -12) + '"/>';
      requestAnimationFrame(schritt);
    }
    regler.addEventListener("input", text);
    text(); requestAnimationFrame(schritt);
  }

  /* ---------------------------------------------------------- Wechselwarm / gleichwarm */
  function temperatur() {
    var box = $("tm"); if (!box) return;
    var regler = $("tm-luft");
    function balken(id, wert, max, txt) { $(id).style.width = Math.max(0, Math.min(100, wert / max * 100)) + "%"; $(id + "-t").textContent = txt; }
    function stufe(p) { return p < 5 ? "keine" : p < 35 ? "gering" : p < 70 ? "mittel" : "hoch"; }
    function zeigen() {
      var L = +regler.value;
      $("tm-luft-t").textContent = L + " °C";
      var eT = L <= 10 ? L : Math.min(L + 4, 38);
      var eA = L < 6 ? 0 : L < 15 ? (L - 6) * 4 : L <= 32 ? 36 + (L - 15) * 3.6 : 96 - (L - 32) * 20;
      var eF = eA * 0.6;
      var mA = L < 0 ? 60 : 85, mF = Math.min(100, 30 + (35 - L) * 1.7);
      balken("tm-e-temp", eT + 5, 45, eT + " °C"); balken("tm-e-akt", eA, 100, eA < 5 ? "Winterstarre" : stufe(eA)); balken("tm-e-fut", eF, 100, stufe(eF));
      balken("tm-m-temp", 37 + 5, 45, "37 °C"); balken("tm-m-akt", mA, 100, "hoch"); balken("tm-m-fut", mF, 100, stufe(mF));
      var t;
      if (L < 6) t = "Bei dieser Kälte ist die Eidechse so kalt wie ihre Umgebung. Sie kann sich nicht bewegen und liegt in Winterstarre in ihrem Versteck. Sie braucht kaum Energie und frisst nichts. Die Maus hält ihre 37 °C. Dafür muss sie sehr viel fressen, denn sie erzeugt ständig Wärme.";
      else if (L < 18) t = "Die Eidechse ist kühl und träge. Sie sucht sonnige Plätze, um sich aufzuwärmen. Die Maus ist voll aktiv, braucht aber viel Futter, um warm zu bleiben.";
      else if (L <= 32) t = "Jetzt ist die Eidechse warm und flink. Sie jagt Insekten. Die Maus braucht weniger Futter als bei Kälte, weil sie weniger Wärme erzeugen muss.";
      else t = "Es ist sehr heiß. Die Eidechse würde sich überhitzen und verkriecht sich im Schatten. Die Maus muss überschüssige Wärme loswerden und ist mittags oft im kühlen Bau.";
      $("tm-text").textContent = t;
    }
    regler.addEventListener("input", zeigen); zeigen();
  }

  function start() { schwimmblase(); temperatur(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
