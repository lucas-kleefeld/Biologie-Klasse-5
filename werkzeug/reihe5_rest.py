"""Reihe 5: Aufgaben, Übungen und Modellseiten."""
import json
import zeichnungen as Z
import zeichnungen5 as Z5

KOPFTEXT = "Getreide, Kartoffel, Obst und Gemüse: was wir von Pflanzen essen und wie der Mensch aus Wildpflanzen Kulturpflanzen gezüchtet hat."
TRAINING_TEXT = "Wiederhole die wichtigsten Inhalte der Reihe: Fachbegriffe und das Erklären der Züchtung in ganzen Sätzen."

AUFGABEN = {
"01-getreide": [
 ("I", "Nenne fünf Getreidearten und je ein Lebensmittel, das daraus hergestellt wird.", 5),
 ("I", "Beschreibe den Aufbau eines Getreidekorns.", 4),
 ("II", "Erkläre, warum Vollkornbrot gesünder ist als Weißbrot.", 4),
 ("II", "Untersuche Ähren verschiedener Getreidearten mit der Lupe. Beschreibe Unterschiede.", 0),
 ("III", "Vergleicht die Zutatenlisten von drei Broten aus dem Supermarkt. Beurteilt, welches am gesündesten ist.", 0),
],
"02-kartoffel": [
 ("I", "Beschreibe, woher die Kartoffel stammt und wie sie nach Europa kam.", 3),
 ("I", "Beschrifte eine Zeichnung der Kartoffelpflanze.", 0),
 ("II", "Erkläre, warum die Kartoffelknolle keine Wurzel ist.", 3),
 ("II", "Führt mit eurer Lehrkraft den Stärkenachweis an Kartoffel, Brot, Apfel und Gurke durch. Notiert die Ergebnisse in einer Tabelle.", 0),
 ("II", "Erkläre, warum aus einer Saatkartoffel eine Pflanze wächst, die der Mutterpflanze genau gleicht.", 3),
 ("III", "Beurteile die Regel: „Grüne Kartoffeln gehören nicht in den Kochtopf.“", 3),
],
"03-obst-und-gemuese": [
 ("I", "Nenne zu jedem Pflanzenteil ein Gemüse.", 4),
 ("II", "Ordne zu: Apfel, Pflaume, Johannisbeere, Walnuss, Birne, Kirsche. Begründe.", 4),
 ("II", "Erkläre, warum die Gurke biologisch eine Frucht ist.", 3),
 ("III", "Erstellt einen Saisonkalender für fünf Obst- und fünf Gemüsesorten aus der Region und begründet, warum es sinnvoll ist, nach Saison einzukaufen.", 0),
],
"04-zuechtung": [
 ("I", "Erkläre die Begriffe Wildpflanze, Kulturpflanze und Auslese.", 4),
 ("II", "Beschreibe am Beispiel des Kohls, wie aus einer Wildpflanze viele Sorten entstehen konnten.", 5),
 ("II", "Erkläre den Unterschied zwischen Auslese und Kreuzung.", 4),
 ("II", "Ein Landwirt möchte Tomaten, die groß sind und nicht krank werden. Erkläre, wie er vorgehen kann.", 4),
 ("III", "Vergleiche die Züchtung von Nutzpflanzen mit der Zucht von Hunden (Reihe 2). Was ist gleich?", 3),
],
}

UEBUNGEN = [
{
"slug": "r5-gemuese-sortieren",
"titel": "Sortieren: Welchen Pflanzenteil essen wir?",
"kurz": "Gemüse den Pflanzenteilen zuordnen",
"typ": "sortieren",
"anleitung": "Ordne jedes Gemüse dem Pflanzenteil zu, den wir davon essen.",
"daten": {"kategorien": ["Wurzel", "Sprossachse", "Blatt", "Blüte", "Frucht", "Samen"], "eintraege": [
 {"text": "Möhre", "kategorie": "Wurzel"},
 {"text": "Radieschen", "kategorie": "Wurzel"},
 {"text": "Spargel", "kategorie": "Sprossachse"},
 {"text": "Kohlrabi", "kategorie": "Sprossachse"},
 {"text": "Spinat", "kategorie": "Blatt"},
 {"text": "Kopfsalat", "kategorie": "Blatt"},
 {"text": "Brokkoli", "kategorie": "Blüte"},
 {"text": "Blumenkohl", "kategorie": "Blüte"},
 {"text": "Gurke", "kategorie": "Frucht"},
 {"text": "Paprika", "kategorie": "Frucht"},
 {"text": "Erbse", "kategorie": "Samen"},
 {"text": "Linse", "kategorie": "Samen"}
]}
},
{
"slug": "r5-getreide-zuordnen",
"titel": "Zuordnen: Getreidekorn und Getreidearten",
"kurz": "Teile des Korns und Getreidearten",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Begriff die passende Beschreibung.",
"daten": {"paare": [
 {"links": "Kleie", "rechts": "gemahlene Schale mit vielen Ballaststoffen"},
 {"links": "Mehlkörper", "rechts": "Nährstoffvorrat, vor allem Stärke"},
 {"links": "Keimling", "rechts": "daraus wächst eine neue Pflanze"},
 {"links": "Hafer", "rechts": "Körner in einer lockeren Rispe"},
 {"links": "Gerste", "rechts": "Ähre mit sehr langen Grannen"},
 {"links": "Mais", "rechts": "Körner an einem Kolben"}
]}
},
{
"slug": "r5-kartoffel-lueckentext",
"titel": "Lückentext: Die Kartoffel",
"kurz": "Knolle, Ausläufer und Stärke",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Die Kartoffel stammt aus [[Südamerika]]. Unter der Erde bildet sie lange [[Ausläufer]]. An ihren Enden entstehen die [[Knollen]]. Darin speichert die Pflanze [[Stärke]]. Aus den [[Augen]] der Knolle wachsen neue Triebe. Diese Vermehrung ohne Befruchtung heißt [[ungeschlechtliche]] Vermehrung.</p><p>Die grünen Beeren der Kartoffel sind [[giftig]]. Gibt man [[Iod]]-Kaliumiodid-Lösung auf eine Kartoffelscheibe, färbt sie sich [[blauschwarz]].</p>"}
},
{
"slug": "r5-kohl-zuordnen",
"titel": "Zuordnen: Kohlsorten",
"kurz": "Welcher Teil des Wildkohls wurde verändert?",
"typ": "zuordnen",
"anleitung": "Welcher Teil des Wildkohls ist bei der Kohlsorte besonders groß geworden?",
"daten": {"paare": [
 {"links": "Weißkohl", "rechts": "Endknospe"},
 {"links": "Kohlrabi", "rechts": "Sprossachse"},
 {"links": "Blumenkohl", "rechts": "Blütenstand"},
 {"links": "Rosenkohl", "rechts": "Seitenknospen"},
 {"links": "Grünkohl", "rechts": "Blätter"}
]}
},
{
"slug": "r5-zuechtung-reihenfolge",
"titel": "Reihenfolge: Auslesezüchtung",
"kurz": "So entsteht eine neue Sorte",
"typ": "reihenfolge",
"anleitung": "Bringe die Schritte der Auslesezüchtung beim Mais in die richtige Reihenfolge.",
"daten": {"schritte": [
 "Menschen sammeln Samen der wilden Teosinte und säen sie aus.",
 "Unter den Pflanzen gibt es kleine Unterschiede, manche haben größere Ähren.",
 "Nur die Samen der Pflanzen mit den größten Ähren werden wieder ausgesät.",
 "In der nächsten Generation sind die Ähren im Durchschnitt etwas größer.",
 "Das wird über sehr viele Generationen wiederholt.",
 "Aus der Teosinte ist der Mais mit großen Kolben geworden."
]}
},
{
"slug": "r5-quiz",
"titel": "Quiz: Nutzpflanzen",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Zu welcher Pflanzenfamilie gehören alle Getreidearten?", "optionen": ["Süßgräser", "Kreuzblütler", "Rosengewächse", "Nachtschattengewächse"], "richtig": 0, "erklaerung": "Getreide sind Gräser mit Halmen und Knoten."},
 {"frage": "Was ist in Vollkornmehl enthalten?", "optionen": ["das ganze Korn", "nur der Mehlkörper", "nur die Schale", "nur der Keimling"], "richtig": 0, "erklaerung": "Darum enthält es mehr Ballaststoffe und Vitamine."},
 {"frage": "Woraus besteht der Mehlkörper vor allem?", "optionen": ["Stärke", "Fett", "Eiweiß", "Wasser"], "richtig": 0, "erklaerung": "Er ist der Nährstoffvorrat für den Keimling."},
 {"frage": "Woher stammt die Kartoffel?", "optionen": ["aus Südamerika", "aus Asien", "aus Afrika", "aus Australien"], "richtig": 0, "erklaerung": "Genauer: aus den Anden."},
 {"frage": "Was ist die Kartoffelknolle?", "optionen": ["eine verdickte unterirdische Sprossachse", "eine Wurzel", "eine Frucht", "ein Samen"], "richtig": 0, "erklaerung": "Sie wächst an den Ausläufern."},
 {"frage": "Welcher Teil der Kartoffelpflanze ist giftig?", "optionen": ["die grünen Beeren", "die gekochte Knolle", "die Stärke", "die Schale gekochter Kartoffeln"], "richtig": 0, "erklaerung": "Sie enthalten Solanin."},
 {"frage": "Was zeigt eine blauschwarze Färbung mit Iod-Lösung an?", "optionen": ["Stärke", "Zucker", "Fett", "Wasser"], "richtig": 0, "erklaerung": "Das ist der Stärkenachweis."},
 {"frage": "Welchen Pflanzenteil essen wir beim Brokkoli?", "optionen": ["die Blüte", "die Wurzel", "den Samen", "die Frucht"], "richtig": 0, "erklaerung": "Genauer: den Blütenstand."},
 {"frage": "Zu welcher Obstgruppe gehört die Kirsche?", "optionen": ["Steinobst", "Kernobst", "Beerenobst", "Schalenobst"], "richtig": 0, "erklaerung": "Ein harter Stein umschließt den Samen."},
 {"frage": "Was ist eine Kulturpflanze?", "optionen": ["eine vom Menschen gezüchtete Pflanze", "eine Pflanze, die nur im Museum steht", "eine Wildpflanze im Wald", "eine giftige Pflanze"], "richtig": 0, "erklaerung": "Sie ist durch Züchtung aus einer Wildpflanze entstanden."},
 {"frage": "Von welcher Pflanze stammen alle Kohlsorten ab?", "optionen": ["vom Wildkohl", "von der Teosinte", "vom Löwenzahn", "von der Kartoffel"], "richtig": 0, "erklaerung": "Er wächst an den Küsten Europas."},
 {"frage": "Was macht man bei der Auslese?", "optionen": ["Nur Pflanzen mit gewünschten Eigenschaften werden vermehrt.", "Man düngt die Pflanzen stärker.", "Man gießt mehr.", "Man pflanzt sie in andere Länder."], "richtig": 0, "erklaerung": "Über viele Generationen verändert sich so die Pflanze."}
]}
},
]

TRAINING = [
{
"slug": "r5-fachbegriffe",
"titel": "Fachbegriffe: Nutzpflanzen",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Nutzpflanze", "rechts": "Pflanze, die der Mensch anbaut und nutzt"},
 {"links": "Kleie", "rechts": "gemahlene Schale des Getreidekorns"},
 {"links": "Knolle", "rechts": "verdickter Speicherteil, zum Beispiel bei der Kartoffel"},
 {"links": "Ausläufer", "rechts": "unterirdische Sprossachse der Kartoffel"},
 {"links": "ungeschlechtliche Vermehrung", "rechts": "Vermehrung ohne Blüte und Befruchtung"},
 {"links": "Stärkenachweis", "rechts": "Iod-Lösung färbt sich blauschwarz"},
 {"links": "Steinobst", "rechts": "Frucht mit hartem Stein um den Samen"},
 {"links": "Wildpflanze", "rechts": "wächst ohne Zutun des Menschen in der Natur"},
 {"links": "Auslese", "rechts": "nur Pflanzen mit gewünschten Eigenschaften vermehren"},
 {"links": "Kreuzung", "rechts": "zwei Sorten miteinander bestäuben, um Eigenschaften zu kombinieren"}
]}
},
{
"slug": "r5-schreiben",
"titel": "Schreibtraining: Züchtung erklären",
"kurz": "Auslese und Vollkorn in ganzen Sätzen",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Erkläre, wie durch Auslese aus der Teosinte der Mais entstehen konnte.",
  "hinweis": "Tipp: Verwende die Begriffe Wildpflanze, Unterschiede, auswählen, Generation und Kulturpflanze.",
  "minWoerter": 40,
  "checkliste": ["Ich habe erklärt, dass die Teosinte eine Wildpflanze ist.", "Ich habe erwähnt, dass es Unterschiede zwischen den Pflanzen gibt.", "Ich habe beschrieben, welche Pflanzen ausgewählt wurden.", "Ich habe erklärt, dass das über viele Generationen geschah."],
  "muster": "Die Teosinte ist eine Wildpflanze aus Mexiko mit kleinen Ähren und wenigen harten Körnern. Die Pflanzen sind nicht alle gleich: Manche haben etwas größere Ähren als andere. Die Menschen haben immer nur die Samen der Pflanzen mit den größten Ähren wieder ausgesät. So waren die Ähren in der nächsten Generation im Durchschnitt etwas größer. Das haben die Menschen über Tausende Jahre und sehr viele Generationen wiederholt. So ist aus der Wildpflanze Teosinte die Kulturpflanze Mais mit großen Kolben geworden."},
 {"frage": "Erkläre einem jüngeren Kind, warum Vollkornbrot gesünder ist als Weißbrot.",
  "hinweis": "Tipp: Beschreibe zuerst kurz den Aufbau des Getreidekorns.",
  "minWoerter": 35,
  "checkliste": ["Ich habe die drei Teile des Korns genannt.", "Ich habe erklärt, was beim Weißmehl fehlt.", "Ich habe gesagt, welche Stoffe in Schale und Keimling stecken."],
  "muster": "Ein Getreidekorn hat außen eine Schale, innen den Mehlkörper und unten einen kleinen Keimling. Für Weißmehl werden Schale und Keimling entfernt, es bleibt fast nur Stärke übrig. In der Schale und im Keimling stecken aber viele Ballaststoffe, Vitamine und Mineralstoffe. Vollkornbrot wird aus dem ganzen Korn gemacht. Darum enthält es mehr gesunde Stoffe und macht länger satt."}
]}
},
]

# ---------------------------------------------------------------- Modell 1: Züchtung
ZUECHTUNG = f"""
<p class="lead">Du bist Pflanzenzüchterin oder Pflanzenzüchter in der Steinzeit. Deine Teosinte-Pflanzen tragen kleine Ähren. Wähle in jeder Generation die zwei Pflanzen aus, deren Samen du wieder aussäen willst. Schaffst du es, Mais mit großen Kolben zu züchten?</p>
<div class="modell" id="zu">
  <p id="zu-kopf"><strong>Generation 1</strong></p>
  <div class="zu-feld" id="zu-feld" role="group" aria-label="Pflanzen der aktuellen Generation"></div>
  <div class="knopfreihe">
    <button type="button" class="knopf" id="zu-weiter" disabled>Diese zwei aussäen</button>
    <button type="button" class="knopf leise" id="zu-neu">Von vorn beginnen</button>
  </div>
  <div class="schritt-text" aria-live="polite"><p id="zu-text">Wähle zwei Pflanzen aus.</p></div>
  <svg id="zu-diagramm" class="ill" viewBox="0 0 640 220" role="img" aria-label="Diagramm: durchschnittliche Körnerzahl pro Generation"></svg>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Züchte zehn Generationen lang und wähle immer die zwei Pflanzen mit den meisten Körnern aus. Beschreibe das Diagramm.</li>
  <li>Beginne von vorn und wähle diesmal immer die zwei Pflanzen mit den wenigsten Körnern. Was passiert?</li>
  <li>Erkläre mit dem Modell, warum die Züchtung von Mais in Wirklichkeit Tausende Jahre gedauert hat.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Im Modell wird nur eine Eigenschaft gezüchtet, die Zahl der Körner, und die Veränderung geht sehr schnell. In Wirklichkeit änderten sich viele Eigenschaften gleichzeitig, und eine Generation dauert ein Jahr. Auch Wetter und Boden beeinflussen, wie groß eine Pflanze wird.</p>
"""

# ---------------------------------------------------------------- Modell 2: Stärkenachweis
PROBEN = [
    ("kartoffel", "Kartoffel", True, "Kartoffelknollen sind ein Stärkespeicher."),
    ("brot", "Brot", True, "Brot wird aus Mehl gebacken, und Mehl besteht vor allem aus Stärke."),
    ("nudeln", "Nudeln (gekocht)", True, "Nudeln werden aus Mehl hergestellt."),
    ("reis", "Reis (gekocht)", True, "Reiskörner sind wie alle Getreidekörner voller Stärke."),
    ("banane", "grüne Banane", True, "Unreife Bananen enthalten viel Stärke. Beim Reifen wird sie in Zucker umgewandelt."),
    ("apfel", "reifer Apfel", False, "Reife Äpfel enthalten Zucker, aber kaum Stärke."),
    ("gurke", "Gurke", False, "Die Gurke besteht fast nur aus Wasser."),
    ("kaese", "Käse", False, "Käse wird aus Milch gemacht und enthält Fett und Eiweiß, aber keine Stärke."),
]

STAERKE = f"""
<p class="lead">Teste verschiedene Lebensmittel mit Iod-Kaliumiodid-Lösung. Wähle eine Probe aus und tropfe die Lösung darauf. Vorher kannst du eine Vermutung abgeben.</p>
<div class="modell" id="st">
  <div class="wahl st-proben" role="group" aria-label="Probe wählen">{''.join(f'<button type="button" data-probe="{k}" aria-pressed="false">{n}</button>' for k, n, *_ in PROBEN)}</div>
  <div class="st-flaeche">
    <svg id="st-bild" class="ill" viewBox="0 0 300 220" role="img" aria-label="Probe auf einem Teller mit Tropfpipette"></svg>
    <div class="schritt-text">
      <p id="st-frage">Wähle eine Probe.</p>
      <div class="wahl" role="group" aria-label="Deine Vermutung" id="st-vermutung" hidden>
        <button type="button" data-v="ja" aria-pressed="false">enthält Stärke</button>
        <button type="button" data-v="nein" aria-pressed="false">keine Stärke</button>
      </div>
      <div class="knopfreihe"><button type="button" class="knopf" id="st-tropfen" disabled>Iod-Lösung auftropfen</button></div>
      <p id="st-ergebnis" aria-live="polite"></p>
    </div>
  </div>
  <div id="st-tabelle"></div>
</div>
<script type="application/json" id="st-daten">{json.dumps({k: {"name": n, "staerke": s, "text": t} for k, n, s, t in PROBEN}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Teste alle acht Proben. Gib vorher jeweils eine Vermutung ab. Wie oft lagst du richtig?</li>
  <li>Ordne die Proben: Welche stammen von Pflanzenteilen, die als Nährstoffspeicher dienen?</li>
  <li>Erkläre, warum eine grüne Banane Stärke enthält, eine reife aber kaum noch.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Im echten Versuch ist die Färbung nicht immer eindeutig. Manche Lebensmittel enthalten nur wenig Stärke und färben sich nur leicht. Iod-Lösung ist ein Laborstoff: Im Unterricht arbeitet man damit nur mit Schutzbrille und unter Aufsicht.</p>
"""

MODELLE = [
 {"slug": "zuechtung-modell", "titel": "Modell: Mais züchten", "kurz": "In zehn Generationen von der Teosinte zum Mais", "inhalt": ZUECHTUNG, "skripte": ["assets/reihe5.js"]},
 {"slug": "staerke-modell", "titel": "Modell: Wo steckt Stärke drin?", "kurz": "Lebensmittel mit Iod-Lösung testen", "inhalt": STAERKE, "skripte": ["assets/reihe5.js"]},
]
