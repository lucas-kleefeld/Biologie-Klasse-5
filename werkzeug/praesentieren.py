"""Seite: So gelingt eure Präsentation (Anleitung für Präsentation und Vortrag)."""


def inhalt(folien, thema_wort):
    folien_html = "".join(f"<li><strong>{t}{'' if t.endswith('?') else ':'}</strong> {b}</li>" if b else f"<li><strong>{t}</strong></li>" for t, b in folien)
    return f"""
<article class="spalte lerntext praesentieren">
  <h1>So gelingt eure Präsentation</h1>
  <p class="lead">Ihr stellt der Klasse {thema_wort} mit einer Präsentation in Keynote vor. Hier steht, worauf es ankommt.</p>

  <h2>1. Vorbereiten</h2>
  <ul>
    <li>Lest den Infotext genau. Klärt Wörter, die ihr nicht versteht.</li>
    <li>Schreibt die wichtigsten Infos in <strong>Stichpunkten</strong> heraus.</li>
    <li>Überlegt: Was ist am wichtigsten? Was finden die anderen spannend?</li>
    <li>Arbeitet ihr in der Gruppe, verteilt die Folien gerecht. Jede und jeder spricht.</li>
  </ul>

  <h2>2. Der Folien-Plan</h2>
  <p>So kann eure Präsentation aufgebaut sein:</p>
  <ol class="folienplan">{folien_html}</ol>

  <h2>3. Die Folien gestalten</h2>
  <ul>
    <li>Jede Folie hat eine <strong>Überschrift</strong> und nur ein Thema.</li>
    <li>Höchstens <strong>5 Stichpunkte</strong> pro Folie. Keine langen Sätze.</li>
    <li><strong>Große Schrift</strong>: mindestens Schriftgröße 24.</li>
    <li>Dunkle Schrift auf hellem Hintergrund. Nur wenige Farben.</li>
    <li><strong>Große, passende Bilder</strong>. Ein gutes Bild sagt oft mehr als viele Wörter.</li>
    <li>Wenige Effekte. Zu viele Animationen lenken ab.</li>
  </ul>

  <h2>4. Den Vortrag halten</h2>
  <ul>
    <li><strong>Frei sprechen</strong>: Schreibt Stichpunkte auf Karteikarten. Lest nicht von der Folie ab.</li>
    <li>Sprecht <strong>laut, deutlich und langsam</strong>.</li>
    <li>Schaut die Klasse an (<strong>Blickkontakt</strong>), nicht die Wand.</li>
    <li>Steht ruhig und gerade. Die Hände dürfen zeigen, was ihr erklärt.</li>
    <li><strong>Erklärt Fachwörter</strong>, die die anderen noch nicht kennen.</li>
    <li>Haltet die <strong>Zeit</strong> ein, die eure Lehrkraft vorgibt.</li>
    <li>Am Ende: Fragt die Klasse „Habt ihr Fragen?“ oder stellt eine Quizfrage.</li>
  </ul>

  <h2>5. Üben</h2>
  <ul>
    <li>Übt den Vortrag vorher mindestens <strong>einmal laut</strong>, zum Beispiel zu Hause oder in der Gruppe.</li>
    <li>Stoppt dabei die Zeit.</li>
  </ul>

  <h2>6. Quellen angeben</h2>
  <ul>
    <li>Schreibt auf, woher eure Infos und Bilder kommen: Internetseite mit Adresse oder Buch mit Titel.</li>
    <li>Die Quellen kommen auf die <strong>letzte Folie</strong>.</li>
    <li>Nehmt Bilder, die man frei benutzen darf, oder macht eigene Fotos und Zeichnungen.</li>
  </ul>

  <div class="merke"><strong>Checkliste vor dem Vortrag</strong>
  <ul class="checkliste">
    <li><label><input type="checkbox"> Ich kenne mein Thema und kann es erklären.</label></li>
    <li><label><input type="checkbox"> Es gibt eine Titelfolie und eine Gliederung.</label></li>
    <li><label><input type="checkbox"> Auf jeder Folie stehen nur wenige Stichpunkte.</label></li>
    <li><label><input type="checkbox"> Die Schrift ist groß und gut lesbar.</label></li>
    <li><label><input type="checkbox"> Die Bilder passen zum Thema.</label></li>
    <li><label><input type="checkbox"> Ich habe Karteikarten mit Stichpunkten.</label></li>
    <li><label><input type="checkbox"> Ich habe den Vortrag laut geübt und die Zeit gestoppt.</label></li>
    <li><label><input type="checkbox"> Die Quellen stehen auf der letzten Folie.</label></li>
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
