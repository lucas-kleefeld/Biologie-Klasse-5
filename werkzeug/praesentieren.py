"""Seite: So gelingt eure Präsentation (Anleitung für Präsentation und Vortrag)."""


def inhalt(folien, thema_wort):
    folien_html = "".join(f"<li><strong>{t}{'' if t.endswith('?') else ':'}</strong> {b}</li>" if b else f"<li><strong>{t}</strong></li>" for t, b in folien)
    return f"""
<article class="spalte lerntext praesentieren">
  <h1>So gelingt eure Präsentation</h1>

  <h2>1. Vorbereiten</h2>
  <ul>
    <li>Lest den Infotext und schreibt die wichtigsten Infos in <strong>Stichpunkten</strong> heraus.</li>
    <li>Verteilt die Folien gerecht. Jede und jeder spricht.</li>
  </ul>

  <h2>2. Der Folien-Plan</h2>
  <ol class="folienplan">{folien_html}</ol>

  <h2>3. Die Folien</h2>
  <ul>
    <li>Pro Folie eine <strong>Überschrift</strong> und höchstens <strong>5 Stichpunkte</strong>.</li>
    <li><strong>Große Schrift</strong> (mindestens 24) und <strong>große, passende Bilder</strong>.</li>
    <li>Auf die letzte Folie kommen die <strong>Quellen</strong>.</li>
  </ul>

  <h2>4. Der Vortrag</h2>
  <ul>
    <li><strong>Frei sprechen</strong> mit Karteikarten, nicht von der Folie ablesen.</li>
    <li><strong>Laut, deutlich und langsam</strong> sprechen und die Klasse <strong>anschauen</strong>.</li>
    <li>Fachwörter erklären und die <strong>Zeit</strong> einhalten.</li>
    <li>Vorher mindestens <strong>einmal laut üben</strong>.</li>
  </ul>

  <div class="merke"><strong>Checkliste</strong>
  <ul class="checkliste">
    <li><label><input type="checkbox"> Ich kann mein Thema erklären.</label></li>
    <li><label><input type="checkbox"> Wenig Text, große Schrift, passende Bilder.</label></li>
    <li><label><input type="checkbox"> Die Quellen stehen auf der letzten Folie.</label></li>
    <li><label><input type="checkbox"> Ich habe den Vortrag laut geübt.</label></li>
  </ul></div>

  <div class="knopfreihe nicht-drucken">
    <button class="knopf leise" type="button" onclick="window.print()">Anleitung drucken</button>
  </div>
</article>"""


CSS = """
/* Anleitung Präsentieren */
.checkliste { list-style: none; padding-left: 0; }
.checkliste li { margin: .35rem 0; }
.checkliste label { display: flex; gap: .6rem; align-items: flex-start; cursor: pointer; }
.checkliste input { width: 1.2rem; height: 1.2rem; margin-top: .2rem; flex: none; }
.folienplan li { margin: .3rem 0; }
"""
