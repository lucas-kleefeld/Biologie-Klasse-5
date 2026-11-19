"""Reihe 6: Aufgaben, Übungen und Modellseiten."""
import json
import zeichnungen6 as Z6

KOPFTEXT = "Wiese und Hecke direkt vor der Haustür: wer dort lebt, wer wen frisst und was jeder tun kann, um die Natur zu schützen."
TRAINING_TEXT = "Wiederhole die wichtigsten Inhalte der Reihe: Fachbegriffe und das Erklären von Nahrungsbeziehungen in ganzen Sätzen."

AUFGABEN = {
"01-wiese": [
 ("I", "Erkläre den Begriff Lebensraum.", 2),
 ("I", "Nenne fünf Pflanzen und fünf Tiere, die auf einer Wiese leben.", 5),
 ("II", "Vergleiche eine Wiese mit einem Rasen. Lege dazu eine Tabelle an.", 4),
 ("II", "Erkläre, warum auf einer Wiese ohne Mähen nach einigen Jahren Büsche wachsen.", 3),
 ("II", "Untersucht je einen Quadratmeter Rasen und Wiese auf dem Schulgelände. Zählt die verschiedenen Pflanzen und Tiere und vergleicht.", 0),
],
"02-hecke": [
 ("I", "Beschreibe den Aufbau einer Hecke.", 3),
 ("I", "Nenne drei Sträucher, die in einer Hecke wachsen.", 3),
 ("II", "Erkläre an Beispielen, warum eine Hecke für Tiere im ganzen Jahr wichtig ist.", 4),
 ("II", "Erkläre, warum man Hecken im Frühjahr und Sommer nicht schneiden darf.", 2),
 ("III", "Ein Landwirt möchte eine Hecke entfernen, um sein Feld zu vergrößern. Beurteile diesen Plan.", 4),
],
"03-nahrungsbeziehungen": [
 ("I", "Erkläre die Begriffe Produzent, Konsument und Zersetzer.", 3),
 ("I", "Stelle eine Nahrungskette mit vier Gliedern aus dem Lebensraum Wiese auf.", 4),
 ("II", "Erkläre, warum jede Nahrungskette mit einer Pflanze beginnt.", 2),
 ("II", "Beschreibe mithilfe des Nahrungsnetzes, was passiert, wenn alle Raupen verschwinden.", 4),
 ("II", "Erkläre die Aufgabe der Zersetzer im Kreislauf der Natur.", 3),
 ("III", "Beurteile die Aussage: „Ein Nahrungsnetz ist stabiler als eine einzelne Nahrungskette.“", 3),
],
"04-naturschutz": [
 ("I", "Nenne vier Ursachen dafür, dass viele Arten seltener werden.", 4),
 ("I", "Erkläre, was die Rote Liste ist.", 2),
 ("II", "Erkläre, warum ein Schottergarten für Insekten und Vögel kaum Nahrung bietet.", 3),
 ("II", "Plant eine Aktion für mehr Natur auf eurem Schulgelände. Beschreibt, welchen Tieren sie hilft.", 0),
 ("III", "Beurteile die Aussage: „Ein einzelner Mensch kann für den Naturschutz nichts tun.“", 4),
],
}

UEBUNGEN = [
{
"slug": "r6-rollen-sortieren",
"titel": "Sortieren: Produzent, Konsument oder Zersetzer?",
"kurz": "Lebewesen ihrer Rolle zuordnen",
"typ": "sortieren",
"anleitung": "Ordne jedes Lebewesen seiner Rolle im Lebensraum zu.",
"daten": {"kategorien": ["Produzent", "Konsument", "Zersetzer"], "eintraege": [
 {"text": "Löwenzahn", "kategorie": "Produzent"},
 {"text": "Gras", "kategorie": "Produzent"},
 {"text": "Weißdorn", "kategorie": "Produzent"},
 {"text": "Heuschrecke", "kategorie": "Konsument"},
 {"text": "Meise", "kategorie": "Konsument"},
 {"text": "Fuchs", "kategorie": "Konsument"},
 {"text": "Feldmaus", "kategorie": "Konsument"},
 {"text": "Regenwurm", "kategorie": "Zersetzer"},
 {"text": "Pilze im Boden", "kategorie": "Zersetzer"},
 {"text": "Bakterien", "kategorie": "Zersetzer"}
]}
},
{
"slug": "r6-kette-reihenfolge",
"titel": "Reihenfolge: Eine Nahrungskette",
"kurz": "Wer wird von wem gefressen?",
"typ": "reihenfolge",
"anleitung": "Bringe die Lebewesen in die richtige Reihenfolge. Beginne mit dem Produzenten.",
"daten": {"schritte": [
 "Löwenzahn",
 "Heuschrecke",
 "Spitzmaus",
 "Schleiereule"
]}
},
{
"slug": "r6-hecke-lueckentext",
"titel": "Lückentext: Lebensraum Hecke",
"kurz": "Aufbau und Bedeutung der Hecke",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>In der Mitte einer Hecke liegt der [[Kern]] mit Bäumen und hohen Sträuchern. Daneben wächst der [[Mantel]] aus dichten, oft [[dornigen]] Sträuchern. Ganz außen liegt der [[Saum]] aus Kräutern und Gräsern.</p><p>Vögel bauen in der Hecke ihre [[Nester]]. Im Herbst finden viele Tiere dort [[Beeren]]. Igel überwintern im [[Laub]] unter der Hecke. Hecken verbinden verschiedene Lebensräume und schützen den Boden vor dem [[Wind]].</p>"}
},
{
"slug": "r6-schutz-sortieren",
"titel": "Sortieren: Hilft das der Natur?",
"kurz": "Gutes und Schlechtes für Tiere und Pflanzen",
"typ": "sortieren",
"anleitung": "Entscheide bei jeder Handlung, ob sie der Natur hilft oder schadet.",
"daten": {"kategorien": ["hilft der Natur", "schadet der Natur"], "eintraege": [
 {"text": "einen Nistkasten aufhängen", "kategorie": "hilft der Natur"},
 {"text": "eine Blumenwiese säen", "kategorie": "hilft der Natur"},
 {"text": "im Herbst einen Laubhaufen liegen lassen", "kategorie": "hilft der Natur"},
 {"text": "ein Insektenhotel bauen", "kategorie": "hilft der Natur"},
 {"text": "einen Schottergarten anlegen", "kategorie": "schadet der Natur"},
 {"text": "den Rasen jede Woche mähen", "kategorie": "schadet der Natur"},
 {"text": "Gift gegen Unkraut spritzen", "kategorie": "schadet der Natur"},
 {"text": "eine Hecke im Mai roden", "kategorie": "schadet der Natur"}
]}
},
{
"slug": "r6-begriffe-zuordnen",
"titel": "Zuordnen: Wer frisst was?",
"kurz": "Tiere und ihre Nahrung",
"typ": "zuordnen",
"anleitung": "Wähle für jedes Tier aus, wovon es sich vor allem ernährt.",
"daten": {"paare": [
 {"links": "Regenwurm", "rechts": "abgestorbene Blätter"},
 {"links": "Raupe", "rechts": "frische Blätter"},
 {"links": "Honigbiene", "rechts": "Nektar und Pollen"},
 {"links": "Meise", "rechts": "Raupen und andere Insekten"},
 {"links": "Sperber", "rechts": "kleine Vögel"},
 {"links": "Feldmaus", "rechts": "Samen und Gräser"}
]}
},
{
"slug": "r6-quiz",
"titel": "Quiz: Lebensraum und Naturschutz",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Was ist ein Lebensraum?", "optionen": ["ein Ort, an dem bestimmte Pflanzen und Tiere leben", "ein Raum im Haus", "ein Tier, das lange lebt", "ein Naturschutzgebiet"], "richtig": 0, "erklaerung": "Wiese, Hecke, Teich und Wald sind Lebensräume."},
 {"frage": "Warum hat eine Wiese mehr Arten als ein Rasen?", "optionen": ["Sie wird seltener gemäht.", "Sie wird öfter gedüngt.", "Sie bekommt mehr Regen.", "Sie liegt immer im Schatten."], "richtig": 0, "erklaerung": "So kommen viele Pflanzen zum Blühen."},
 {"frage": "Wie heißt der äußere Bereich einer Hecke aus Kräutern und Gräsern?", "optionen": ["Saum", "Kern", "Mantel", "Rand"], "richtig": 0, "erklaerung": "Von innen nach außen: Kern, Mantel, Saum."},
 {"frage": "Warum brüten viele Vögel gern in dornigen Sträuchern?", "optionen": ["Die Dornen schützen vor Feinden.", "Die Dornen halten warm.", "Dornen sind essbar.", "Dornen locken Insekten an."], "richtig": 0, "erklaerung": "Katzen und Marder kommen schlecht an die Nester."},
 {"frage": "In welcher Zeit darf man Hecken nicht stark schneiden?", "optionen": ["1. März bis 30. September", "1. Oktober bis 28. Februar", "nur im Dezember", "nie"], "richtig": 0, "erklaerung": "In dieser Zeit brüten die Vögel."},
 {"frage": "Womit beginnt jede Nahrungskette?", "optionen": ["mit einer Pflanze", "mit einem Pflanzenfresser", "mit einem Fleischfresser", "mit einem Zersetzer"], "richtig": 0, "erklaerung": "Pflanzen stellen ihre Nährstoffe selbst her."},
 {"frage": "Was bedeutet der Pfeil in einer Nahrungskette?", "optionen": ["wird gefressen von", "frisst", "ist verwandt mit", "lebt neben"], "richtig": 0, "erklaerung": "Der Pfeil zeigt zu dem, der frisst."},
 {"frage": "Wie nennt man Tiere, die Nahrung aufnehmen müssen?", "optionen": ["Konsumenten", "Produzenten", "Zersetzer", "Erzeuger"], "richtig": 0, "erklaerung": "Konsument bedeutet Verbraucher."},
 {"frage": "Welches Lebewesen ist ein Zersetzer?", "optionen": ["Regenwurm", "Meise", "Löwenzahn", "Fuchs"], "richtig": 0, "erklaerung": "Er frisst abgestorbene Pflanzenteile."},
 {"frage": "Was entsteht, wenn Zersetzer tote Lebewesen abbauen?", "optionen": ["Humus", "Sand", "Wasser", "Stein"], "richtig": 0, "erklaerung": "Humus ist fruchtbarer Boden mit Mineralstoffen."},
 {"frage": "Was steht in der Roten Liste?", "optionen": ["gefährdete Arten", "giftige Pflanzen", "essbare Beeren", "die schönsten Blumen"], "richtig": 0, "erklaerung": "Sie zeigt, welche Arten bedroht sind."},
 {"frage": "Was ist die wichtigste Ursache dafür, dass Arten seltener werden?", "optionen": ["Ihre Lebensräume verschwinden.", "Es regnet zu viel.", "Sie werden zu alt.", "Sie fressen zu viel."], "richtig": 0, "erklaerung": "Wiesen und Hecken werden zu Äckern, Straßen und Häusern."}
]}
},
]

TRAINING = [
{
"slug": "r6-fachbegriffe",
"titel": "Fachbegriffe: Lebensraum und Naturschutz",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Lebensraum", "rechts": "Ort, an dem bestimmte Pflanzen und Tiere leben"},
 {"links": "Artenvielfalt", "rechts": "Anzahl verschiedener Arten in einem Lebensraum"},
 {"links": "Produzent", "rechts": "Pflanze, die ihre Nährstoffe selbst herstellt"},
 {"links": "Konsument", "rechts": "Lebewesen, das Nahrung aufnehmen muss"},
 {"links": "Zersetzer", "rechts": "baut tote Lebewesen zu Humus ab"},
 {"links": "Nahrungskette", "rechts": "zeigt in einer Reihe, wer wen frisst"},
 {"links": "Nahrungsnetz", "rechts": "viele miteinander verknüpfte Nahrungsketten"},
 {"links": "Saum", "rechts": "äußerer Bereich der Hecke aus Kräutern"},
 {"links": "Rote Liste", "rechts": "Verzeichnis gefährdeter Arten"},
 {"links": "Naturschutzgebiet", "rechts": "geschütztes Gebiet mit strengen Regeln"}
]}
},
{
"slug": "r6-schreiben",
"titel": "Schreibtraining: Nahrungsbeziehungen erklären",
"kurz": "Nahrungsnetz und Naturschutz in ganzen Sätzen",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Durch Gift im Garten sterben fast alle Raupen. Erkläre mithilfe des Nahrungsnetzes, welche Folgen das für andere Lebewesen hat.",
  "hinweis": "Tipp: Denke an die Fressfeinde der Raupe, an ihre Futterpflanzen und an die Tiere weiter oben im Netz.",
  "minWoerter": 40,
  "checkliste": ["Ich habe Tiere genannt, die Raupen fressen.", "Ich habe erklärt, dass diese Tiere weniger Nahrung haben.", "Ich habe die Folgen für Tiere weiter oben im Netz beschrieben.", "Ich habe die Folgen für die Pflanzen beschrieben."],
  "muster": "Raupen werden von Meisen, Amseln und Igeln gefressen. Wenn die Raupen sterben, haben diese Tiere weniger Nahrung. Die Meise frisst zwar auch Heuschrecken, findet aber insgesamt weniger Futter und kann weniger Junge großziehen. Dann hat auch der Sperber weniger Meisen zum Jagen. Die Brennnessel wird dagegen weniger angefressen und kann sich stärker ausbreiten. Weil viele Tiere mehr als eine Nahrung haben, bricht das Netz nicht sofort zusammen, aber viele Arten werden seltener."},
 {"frage": "Deine Familie möchte den Vorgarten neu gestalten. Erkläre, warum eine Blumenwiese mit einer Hecke besser für die Natur ist als ein Schottergarten.",
  "hinweis": "Tipp: Verwende die Begriffe Lebensraum, Nahrung, Versteck und Artenvielfalt.",
  "minWoerter": 35,
  "checkliste": ["Ich habe erklärt, welche Nahrung Wiese und Hecke bieten.", "Ich habe Verstecke oder Nistplätze genannt.", "Ich habe erklärt, warum ein Schottergarten kaum Lebensraum bietet.", "Ich habe den Begriff Artenvielfalt verwendet."],
  "muster": "Auf einer Blumenwiese blühen viele verschiedene Pflanzen. Bienen, Hummeln und Schmetterlinge finden dort Nektar und Pollen. In der Hecke bauen Vögel ihre Nester, und im Herbst gibt es Beeren als Futter. Unter der Hecke können Igel im Laub überwintern. Ein Schottergarten besteht dagegen fast nur aus Steinen. Dort wachsen kaum Pflanzen, deshalb finden Tiere weder Nahrung noch Verstecke. Eine Blumenwiese mit Hecke ist also ein Lebensraum für viele Arten und erhöht die Artenvielfalt."}
]}
},
]

# ---------------------------------------------------------------- Modell 1: Nahrungsnetz
NETZ = f"""
<p class="lead">Was passiert, wenn eine Art aus dem Nahrungsnetz verschwindet? Klicke eine Pflanze oder ein Tier an, um es zu entfernen. Das Modell zeigt dir, welche anderen Arten davon betroffen sind.</p>
<div class="modell" id="nn">
  {Z6.nahrungsnetz(interaktiv=True)}
  <div class="nn-legende" aria-hidden="true">
    <span><i class="nn-l weg"></i>entfernt</span>
    <span><i class="nn-l hunger"></i>verschwindet, weil die Nahrung fehlt</span>
    <span><i class="nn-l knapp"></i>hat weniger Nahrung</span>
    <span><i class="nn-l mehr"></i>wird weniger gefressen, kann häufiger werden</span>
  </div>
  <div class="knopfreihe"><button type="button" class="knopf leise" id="nn-neu">Alle Arten zurückholen</button></div>
  <div class="schritt-text" aria-live="polite"><div id="nn-text"><p>Klicke eine Art an.</p></div></div>
</div>
<script type="application/json" id="nn-daten">{json.dumps({"arten": {k: {"name": v[0], "rolle": v[1]} for k, v in Z6.NETZ_ARTEN.items()}, "fressen": Z6.NETZ_FRESSEN}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Entferne die Raupe. Beschreibe, welche Tiere betroffen sind und warum.</li>
  <li>Hole alle Arten zurück. Entferne nun den Fuchs. Erkläre, welche Tiere davon profitieren.</li>
  <li>Finde heraus, welche Pflanze du entfernen musst, damit eine Tierart ganz verschwindet. Erkläre.</li>
  <li>Entferne nacheinander Gras und Löwenzahn. Beschreibe, was mit dem Netz passiert.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Das Netz zeigt nur wenige Arten. In Wirklichkeit leben auf Wiese und Hecke Hunderte Arten, und viele Tiere fressen noch mehr verschiedene Nahrung. Tiere können auch in andere Lebensräume ausweichen. Das Modell zeigt nicht, wie viele Tiere einer Art es gibt.</p>
"""

# ---------------------------------------------------------------- Modell 2: Mähen
MAEHEN = """
<p class="lead">Wie oft sollte eine Wiese gemäht werden? Stelle mit dem Regler ein, wie oft im Jahr gemäht wird. Das Modell zeigt dir, wie viele verschiedene Blütenpflanzen und wie viele Insekten auf einem Stück Wiese leben.</p>
<div class="modell" id="mw">
  <svg id="mw-bild" class="ill" viewBox="0 0 640 260" role="img" aria-label="Ein Stück Wiese"></svg>
  <div class="modell-steuerung"><label for="mw-m">Mähen pro Jahr: <strong id="mw-m-t"></strong></label><input type="range" id="mw-m" min="0" max="8" step="1" value="8" class="breit-regler"></div>
  <div class="modell-steuerung"><label><input type="checkbox" id="mw-streifen"> beim Mähen einen Blühstreifen stehen lassen</label></div>
  <div class="mw-werte">
    <div><span>verschiedene Blütenpflanzen</span><div class="mw-balken"><i id="mw-b1"></i></div><strong id="mw-w1"></strong></div>
    <div><span>Insekten (Anzahl im Vergleich)</span><div class="mw-balken"><i id="mw-b2"></i></div><strong id="mw-w2"></strong></div>
  </div>
  <div class="schritt-text" aria-live="polite"><p id="mw-text"></p></div>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Stelle den Regler nacheinander auf alle Werte. Notiere jeweils die Zahl der Blütenpflanzen in einer Tabelle.</li>
  <li>Bestimme, bei welcher Mähhäufigkeit die meisten Arten vorkommen. Erkläre.</li>
  <li>Erkläre, warum auf einer Wiese, die nie gemäht wird, die Artenvielfalt mit den Jahren wieder abnimmt.</li>
  <li>Schalte den Blühstreifen ein. Beschreibe, wie sich die Zahl der Insekten verändert, und erkläre.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Zahlen sind ausgedacht, zeigen aber den Zusammenhang, den man auf echten Wiesen findet. Wie viele Arten wachsen, hängt auch von Boden, Dünger, Wetter und dem Zeitpunkt des Mähens ab. Das Modell zeigt nur ein einziges Jahr.</p>
"""

MODELLE = [
 {"slug": "netz-modell", "titel": "Modell: Nahrungsnetz", "kurz": "Eine Art entfernen und die Folgen beobachten", "inhalt": NETZ, "skripte": ["assets/reihe6.js"]},
 {"slug": "maehen-modell", "titel": "Modell: Wiese oder Rasen?", "kurz": "Wie oft gemäht wird, entscheidet über die Vielfalt", "inhalt": MAEHEN, "skripte": ["assets/reihe6.js"]},
]
