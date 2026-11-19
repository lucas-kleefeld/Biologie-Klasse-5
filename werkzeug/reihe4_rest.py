"""Reihe 4: Aufgaben, Übungen und Modellseiten."""
import zeichnungen as Z
import zeichnungen4 as Z4

KOPFTEXT = "Wie Blütenpflanzen gebaut sind, wie aus einer Blüte Frucht und Samen werden, wie Samen verbreitet werden und was sie zum Keimen brauchen."
TRAINING_TEXT = "Wiederhole die wichtigsten Inhalte der Reihe: Fachbegriffe und das Erklären von Versuchen in ganzen Sätzen."

AUFGABEN = {
"01-pflanze": [
 ("I", "Nenne die vier Grundorgane einer Blütenpflanze und ihre Aufgaben.", 4),
 ("II", "Grabe vorsichtig eine kleine Pflanze (zum Beispiel Löwenzahn) aus, säubere die Wurzel und fertige eine beschriftete biologische Zeichnung an.", 0),
 ("II", "Erkläre den Versuch mit der gefärbten Tulpe.", 4),
 ("II", "Erkläre, warum Pflanzen nicht fressen müssen.", 3),
 ("III", "Kartoffel, Möhre und Kohlrabi sind veränderte Grundorgane. Recherchiere, welche, und erkläre, wozu sie der Pflanze dienen.", 4),
],
"02-bluete": [
 ("I", "Beschrifte den Längsschnitt einer Blüte.", 0),
 ("I", "Ordne die Blütenteile den männlichen und weiblichen Teilen der Blüte zu.", 3),
 ("II", "Fertige von einer echten Blüte, zum Beispiel einer Tulpe oder Rapsblüte, ein Legebild an. Zähle die Teile.", 0),
 ("II", "Beschreibe die Aufgaben von Kelchblättern, Kronblättern, Staubblättern und Stempel.", 5),
 ("III", "Vergleiche die Blüte von Kirsche und Tulpe. Was ist gleich, was ist verschieden?", 4),
],
"03-bestaeubung": [
 ("I", "Erkläre den Unterschied zwischen Bestäubung und Befruchtung.", 4),
 ("II", "Vergleiche insektenbestäubte und windbestäubte Blüten in einer Tabelle.", 5),
 ("II", "Beschreibe mithilfe der Abbildung, wie aus einer Kirschblüte eine Kirsche wird.", 5),
 ("II", "Erkläre, warum Menschen mit Heuschnupfen vor allem unter Gräsern und Birken leiden und kaum unter Rosen.", 3),
 ("III", "Ein Obstbauer stellt Bienenstöcke in seine Plantage. Beurteile, warum sich das für ihn lohnt.", 3),
],
"04-verbreitung": [
 ("I", "Nenne vier Verbreitungsarten mit je einem Beispiel.", 4),
 ("II", "Führt den Versuch zur Flugzeit durch. Notiert eure Messwerte in einer Tabelle und erklärt das Ergebnis.", 0),
 ("II", "Erkläre, warum es für Pflanzen ein Vorteil ist, ihre Samen weit zu verbreiten.", 3),
 ("II", "Sammle auf einem Spaziergang verschiedene Früchte. Ordne sie nach ihrer Verbreitungsart.", 0),
 ("III", "Erkläre an einem Beispiel, was Bionik bedeutet.", 3),
],
"05-keimung": [
 ("I", "Beschreibe den Aufbau eines Bohnensamens.", 4),
 ("I", "Beschreibe die Keimung einer Bohne in der richtigen Reihenfolge.", 5),
 ("II", "Werte die Versuchsreihe im Lerntext aus: Welche Bedingungen braucht ein Samen zum Keimen?", 4),
 ("II", "Plane einen Versuch, mit dem man zeigen kann, dass junge Pflanzen zum Wachsen Licht brauchen.", 5),
 ("III", "Säe Kresse und miss eine Woche lang jeden Tag die Höhe. Stelle deine Messwerte in einem Diagramm dar.", 0),
],
}

UEBUNGEN = [
{
"slug": "r4-organe-zuordnen",
"titel": "Zuordnen: Grundorgane und Blütenteile",
"kurz": "Pflanzenteile und ihre Aufgaben",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Pflanzenteil die passende Aufgabe. Prüfen kannst du, wenn alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Wurzel", "rechts": "verankert die Pflanze und nimmt Wasser auf"},
 {"links": "Sprossachse", "rechts": "trägt die Pflanze und leitet Wasser"},
 {"links": "Laubblatt", "rechts": "stellt mithilfe von Licht Nährstoffe her"},
 {"links": "Kronblatt", "rechts": "lockt Insekten mit Farbe an"},
 {"links": "Staubbeutel", "rechts": "bildet den Pollen"},
 {"links": "Narbe", "rechts": "fängt Pollenkörner auf"},
 {"links": "Fruchtknoten", "rechts": "enthält die Samenanlage und wird zur Frucht"}
]}
},
{
"slug": "r4-bluete-lueckentext",
"titel": "Lückentext: Die Blüte",
"kurz": "Blütenteile von außen nach innen",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Ganz außen schützen die grünen [[Kelchblätter]] die Knospe. Die farbigen [[Kronblätter]] locken Insekten an. Die Staubblätter bestehen aus [[Staubfaden]] und [[Staubbeutel]]. Darin entsteht der [[Pollen]].</p><p>In der Mitte steht der [[Stempel]]. Er besteht aus der klebrigen [[Narbe]], dem [[Griffel]] und dem [[Fruchtknoten]]. Darin liegt die [[Samenanlage]].</p>"}
},
{
"slug": "r4-befruchtung-reihenfolge",
"titel": "Reihenfolge: Von der Blüte zur Frucht",
"kurz": "Bestäubung, Befruchtung, Frucht",
"typ": "reihenfolge",
"anleitung": "Bringe die Schritte in die richtige Reihenfolge. Beginne mit der Biene.",
"daten": {"schritte": [
 "Eine Biene sammelt Nektar, und Pollen bleibt in ihrem Haarkleid hängen.",
 "In der nächsten Blüte streift sie Pollen an der Narbe ab.",
 "Aus dem Pollenkorn wächst ein Pollenschlauch durch den Griffel.",
 "Die männliche Keimzelle verschmilzt mit der Eizelle in der Samenanlage.",
 "Kronblätter und Staubblätter verwelken.",
 "Aus dem Fruchtknoten wird die Frucht, aus der Samenanlage der Samen."
]}
},
{
"slug": "r4-verbreitung-sortieren",
"titel": "Sortieren: Wie werden die Samen verbreitet?",
"kurz": "Pflanzen nach ihrer Verbreitungsart ordnen",
"typ": "sortieren",
"anleitung": "Ordne jede Pflanze ihrer Verbreitungsart zu.",
"daten": {"kategorien": ["Wind", "Tiere", "Wasser", "selbst"], "eintraege": [
 {"text": "Löwenzahn", "kategorie": "Wind"},
 {"text": "Ahorn", "kategorie": "Wind"},
 {"text": "Kirsche", "kategorie": "Tiere"},
 {"text": "Klette", "kategorie": "Tiere"},
 {"text": "Eiche", "kategorie": "Tiere"},
 {"text": "Kokospalme", "kategorie": "Wasser"},
 {"text": "Seerose", "kategorie": "Wasser"},
 {"text": "Springkraut", "kategorie": "selbst"}
]}
},
{
"slug": "r4-bestaeubung-sortieren",
"titel": "Sortieren: Insekten oder Wind?",
"kurz": "Merkmale von Blüten",
"typ": "sortieren",
"anleitung": "Passt das Merkmal zu Blüten, die von Insekten bestäubt werden, oder zu Blüten, die der Wind bestäubt?",
"daten": {"kategorien": ["Insektenbestäubung", "Windbestäubung"], "eintraege": [
 {"text": "große, farbige Kronblätter", "kategorie": "Insektenbestäubung"},
 {"text": "Duft", "kategorie": "Insektenbestäubung"},
 {"text": "Nektar", "kategorie": "Insektenbestäubung"},
 {"text": "klebriger Pollen", "kategorie": "Insektenbestäubung"},
 {"text": "kleine, unscheinbare Blüten", "kategorie": "Windbestäubung"},
 {"text": "riesige Mengen leichter Pollen", "kategorie": "Windbestäubung"},
 {"text": "Blüten hängen frei im Wind, oft vor den Blättern", "kategorie": "Windbestäubung"},
 {"text": "Hasel, Birke und Gräser", "kategorie": "Windbestäubung"}
]}
},
{
"slug": "r4-quiz",
"titel": "Quiz: Blütenpflanzen",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Welches Grundorgan nimmt Wasser aus dem Boden auf?", "optionen": ["die Wurzel", "das Laubblatt", "die Blüte", "die Sprossachse"], "richtig": 0, "erklaerung": "Genauer: die feinen Wurzelhaare."},
 {"frage": "Wo stellt die Pflanze ihre Nährstoffe her?", "optionen": ["in den grünen Laubblättern", "in der Wurzel", "in der Blüte", "im Samen"], "richtig": 0, "erklaerung": "Dafür braucht sie Licht."},
 {"frage": "Wo entsteht der Pollen?", "optionen": ["im Staubbeutel", "im Fruchtknoten", "in der Narbe", "im Kelchblatt"], "richtig": 0, "erklaerung": "Der Staubbeutel sitzt auf dem Staubfaden."},
 {"frage": "Woraus besteht der Stempel?", "optionen": ["Narbe, Griffel, Fruchtknoten", "Staubfaden und Staubbeutel", "Kelch und Krone", "Wurzel und Stängel"], "richtig": 0, "erklaerung": "Er ist der weibliche Teil der Blüte."},
 {"frage": "Was ist Bestäubung?", "optionen": ["Pollen gelangt auf die Narbe.", "Eizelle und Keimzelle verschmelzen.", "Der Samen keimt.", "Die Frucht fällt ab."], "richtig": 0, "erklaerung": "Danach folgt die Befruchtung."},
 {"frage": "Welche Pflanze wird vom Wind bestäubt?", "optionen": ["Hasel", "Kirsche", "Apfel", "Sonnenblume"], "richtig": 0, "erklaerung": "Windblüten sind unscheinbar und bilden viel Pollen."},
 {"frage": "Was wächst nach der Bestäubung durch den Griffel?", "optionen": ["der Pollenschlauch", "die Keimwurzel", "der Staubfaden", "die Samenschale"], "richtig": 0, "erklaerung": "Er wächst bis zur Samenanlage."},
 {"frage": "Woraus entsteht die Frucht?", "optionen": ["aus dem Fruchtknoten", "aus dem Staubbeutel", "aus den Kronblättern", "aus der Narbe"], "richtig": 0, "erklaerung": "Aus der Samenanlage entsteht der Samen."},
 {"frage": "Wie werden die Samen des Löwenzahns verbreitet?", "optionen": ["durch den Wind", "durch Wasser", "sie werden geschleudert", "durch Eichhörnchen"], "richtig": 0, "erklaerung": "Mit kleinen Schirmchen."},
 {"frage": "Was enthalten die Keimblätter der Bohne?", "optionen": ["einen Nährstoffvorrat", "Pollen", "Nektar", "Wasser für ein Jahr"], "richtig": 0, "erklaerung": "Davon lebt der Keimling, bis er selbst Nährstoffe herstellt."},
 {"frage": "Was braucht ein Samen NICHT zum Keimen?", "optionen": ["Licht", "Wasser", "Wärme", "Luft"], "richtig": 0, "erklaerung": "Licht braucht erst die junge Pflanze zum Wachsen."},
 {"frage": "Was wächst bei der Keimung zuerst?", "optionen": ["die Keimwurzel", "die Blüte", "die Laubblätter", "die Frucht"], "richtig": 0, "erklaerung": "Sie verankert den Keimling und nimmt Wasser auf."}
]}
},
]

TRAINING = [
{
"slug": "r4-fachbegriffe",
"titel": "Fachbegriffe: Blütenpflanzen",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Grundorgane", "rechts": "Wurzel, Sprossachse, Laubblatt und Blüte"},
 {"links": "Pollen", "rechts": "Blütenstaub mit den männlichen Keimzellen"},
 {"links": "Stempel", "rechts": "weiblicher Teil der Blüte"},
 {"links": "Nektar", "rechts": "süßer Saft, der Insekten anlockt"},
 {"links": "Bestäubung", "rechts": "Pollen gelangt auf die Narbe"},
 {"links": "Befruchtung", "rechts": "männliche Keimzelle verschmilzt mit der Eizelle"},
 {"links": "Frucht", "rechts": "entsteht aus dem Fruchtknoten"},
 {"links": "Samen", "rechts": "entsteht aus der Samenanlage"},
 {"links": "Keimblätter", "rechts": "Nährstoffvorrat im Samen"},
 {"links": "Keimung", "rechts": "Samen quillt, und der Keimling beginnt zu wachsen"}
]}
},
{
"slug": "r4-schreiben",
"titel": "Schreibtraining: Versuche erklären",
"kurz": "Keimungsversuch und Weg zur Frucht",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Erkläre, wie man mit einer Versuchsreihe herausfinden kann, ob Samen zum Keimen Wärme brauchen.",
  "hinweis": "Tipp: Beschreibe beide Ansätze und was in beiden gleich sein muss.",
  "minWoerter": 40,
  "checkliste": ["Ich habe zwei Ansätze beschrieben.", "Ich habe gesagt, was in beiden gleich ist.", "Ich habe beachtet, dass nur die Wärme verschieden ist.", "Ich habe ein mögliches Ergebnis beschrieben."],
  "muster": "Man nimmt zwei gleiche Schalen mit feuchter Watte und gleich vielen Bohnensamen. Beide Schalen bekommen gleich viel Wasser und Luft und stehen im Dunkeln, damit nur die Temperatur verschieden ist. Eine Schale steht in einem warmen, dunklen Schrank, die andere im Kühlschrank. Nach einigen Tagen vergleicht man die Schalen. Wenn nur die Samen im Warmen gekeimt sind, zeigt der Versuch, dass Samen Wärme zum Keimen brauchen."},
 {"frage": "Erkläre, wie aus einer Kirschblüte eine Kirsche wird. Verwende die Begriffe Bestäubung, Pollenschlauch, Befruchtung, Fruchtknoten und Samenanlage.",
  "hinweis": "Tipp: Erzähle der Reihe nach und beginne mit der Biene.",
  "minWoerter": 50,
  "checkliste": ["Ich habe die Bestäubung erklärt.", "Ich habe den Pollenschlauch beschrieben.", "Ich habe die Befruchtung erklärt.", "Ich habe gesagt, woraus Frucht und Samen entstehen."],
  "muster": "Eine Biene besucht eine Kirschblüte, um Nektar zu trinken. Dabei bleibt Pollen an ihr hängen. In der nächsten Blüte streift sie den Pollen an der klebrigen Narbe ab. Das ist die Bestäubung. Aus dem Pollenkorn wächst ein Pollenschlauch durch den Griffel bis zur Samenanlage im Fruchtknoten. Dort verschmilzt die männliche Keimzelle mit der Eizelle. Das ist die Befruchtung. Danach wird aus dem Fruchtknoten das Fruchtfleisch der Kirsche und aus der Samenanlage der Kern, also der Samen."}
]}
},
]

# ---------------------------------------------------------------- Modell 1: Blüte erkunden
_info = "".join(f'<li data-teil="{k}"><strong>{n}</strong>: {t}</li>' for k, n, t in Z4.BLUETEN_TEILE)

BLUETE = f"""
<p class="lead">Tippe auf einen Teil der Blüte, um seinen Namen und seine Aufgabe zu sehen. Im Suchspiel nennt das Modell einen Blütenteil, und du findest ihn.</p>
<div class="modell sk-modell" id="sk">
  <div class="wahl" role="group" aria-label="Modus wählen">
    <button type="button" data-modus="erkunden" aria-pressed="true">Erkunden</button>
    <button type="button" data-modus="suchen" aria-pressed="false">Suchspiel</button>
  </div>
  <div class="sk-flaeche">
    {Z4.bluete_bild(beschriften=False, interaktiv=True)}
    <div class="schritt-text sk-text" aria-live="polite"><h3 id="sk-titel">Tippe auf einen Blütenteil</h3><p id="sk-erkl">Du kannst auch mit der Tab-Taste von Teil zu Teil springen und mit der Eingabetaste auswählen.</p><p id="sk-stand" class="legende"></p></div>
  </div>
</div>
<details class="sk-liste"><summary>Alle Blütenteile als Liste</summary><ul>{_info}</ul></details>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Erkunde alle Blütenteile. Lege eine Tabelle an: Blütenteil, Aufgabe, männlich oder weiblich.</li>
  <li>Spiele das Suchspiel, bis du alle neun Teile ohne Fehler findest.</li>
  <li>Untersuche eine echte Blüte mit der Lupe und finde dieselben Teile.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Zeichnung ist ein vereinfachter Schnitt durch eine Kirschblüte. Eine echte Kirschblüte hat fünf Kronblätter und etwa zwanzig bis dreißig Staubblätter. Im Schnitt sieht man davon nur einige.</p>
"""

# ---------------------------------------------------------------- Modell 2: Keimungsversuch
KEIMUNG = """
<p class="lead">Plane deinen eigenen Keimungsversuch. Lege fest, welche Bedingungen deine Bohnensamen bekommen, und starte den Versuch. Das Modell zeigt dir das Ergebnis nach 10 Tagen.</p>
<div class="modell" id="kv">
  <div class="kv-bedingungen" role="group" aria-label="Bedingungen wählen">
    <label class="schalter"><input type="checkbox" id="kv-wasser" checked> Wasser</label>
    <label class="schalter"><input type="checkbox" id="kv-waerme" checked> Wärme (20 °C)</label>
    <label class="schalter"><input type="checkbox" id="kv-luft" checked> Luft</label>
    <label class="schalter"><input type="checkbox" id="kv-licht" checked> Licht</label>
  </div>
  <p class="legende" id="kv-ort"></p>
  <div class="knopfreihe"><button type="button" class="knopf" id="kv-start">Versuch starten</button></div>
  <svg id="kv-bild" class="ill" viewBox="0 0 640 320" role="img" aria-label="Glas mit Bohnensamen und dem Ergebnis des Versuchs"></svg>
  <div class="modell-steuerung"><label for="kv-tag">Tag: <strong id="kv-tag-t">0</strong></label><input type="range" id="kv-tag" min="0" max="10" value="0" class="breit-regler" disabled></div>
  <div class="schritt-text" aria-live="polite"><p id="kv-text">Wähle die Bedingungen und starte den Versuch.</p></div>
  <div id="kv-protokoll"></div>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Führe fünf Versuche durch: einmal mit allen Bedingungen und viermal ohne jeweils eine Bedingung. Notiere die Ergebnisse in einer Tabelle.</li>
  <li>Werte deine Tabelle aus: Was braucht ein Samen zum Keimen, was braucht die junge Pflanze zum Wachsen?</li>
  <li>Erkläre, warum man bei jedem Versuch nur eine Bedingung weglassen darf.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Echte Samen keimen nicht alle gleich schnell, manche keimen gar nicht. Das Modell zeigt nur, was typischerweise passiert. Ein Versuch „ohne Luft“ ist in Wirklichkeit schwierig: Man legt die Samen dafür ganz unter abgekochtes Wasser. Dann fehlt ihnen Sauerstoff.</p>
"""

MODELLE = [
 {"slug": "bluete-modell", "titel": "Modell: Die Blüte erkunden", "kurz": "Blütenteile antippen, Namen und Aufgaben lernen, Suchspiel", "inhalt": BLUETE, "skripte": ["assets/reihe4.js"]},
 {"slug": "keimung-modell", "titel": "Modell: Mein Keimungsversuch", "kurz": "Bedingungen wählen und Bohnen keimen lassen", "inhalt": KEIMUNG, "skripte": ["assets/reihe4.js"]},
]
