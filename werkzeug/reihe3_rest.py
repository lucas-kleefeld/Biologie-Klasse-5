"""Reihe 3: Aufgaben, Übungen und Modellseiten."""
import zeichnungen as Z
import zeichnungen3 as Z3

KOPFTEXT = "Fische, Amphibien, Reptilien, Vögel und Säugetiere: wie sie gebaut sind, wie sie atmen und sich fortpflanzen und wie sie an ihren Lebensraum angepasst sind."
TRAINING_TEXT = "Wiederhole die wichtigsten Inhalte der Reihe: Fachbegriffe und das Vergleichen der Wirbeltierklassen in ganzen Sätzen."

AUFGABEN = {
"01-fische": [
 ("I", "Beschrifte die Abbildung eines Fisches mit den Namen der Flossen und Körperteile.", 0),
 ("I", "Beschreibe, wie ein Fisch mit Kiemen atmet.", 4),
 ("II", "Erkläre an drei Beispielen, wie der Körperbau des Fisches an das Leben im Wasser angepasst ist.", 5),
 ("II", "Erkläre, warum Fische so viele Eier legen.", 3),
 ("III", "Ein Fisch, der an Land liegt, erstickt, obwohl dort viel Sauerstoff ist. Stelle eine Vermutung auf, warum.", 3),
],
"02-amphibien": [
 ("I", "Beschreibe die Entwicklung vom Laich zum Frosch in der richtigen Reihenfolge.", 5),
 ("I", "Erkläre den Begriff Metamorphose.", 2),
 ("II", "Vergleiche die Atmung einer Kaulquappe mit der Atmung eines erwachsenen Frosches.", 4),
 ("II", "Erkläre, warum Frösche an feuchten Orten leben müssen.", 3),
 ("III", "Plant eine Aktion zum Schutz von Amphibien an eurer Schule oder in eurem Ort. Begründet, warum sie hilft.", 0),
],
"03-reptilien": [
 ("I", "Nenne drei Merkmale von Reptilien.", 3),
 ("II", "Werte das Diagramm im Lerntext aus: Wie verändert sich die Körpertemperatur von Eidechse und Maus im Laufe des Tages?", 5),
 ("II", "Erkläre, warum Reptilien anders als Amphibien auch in trockenen Gebieten leben können.", 4),
 ("II", "Erkläre, warum eine Eidechse am Morgen langsam ist und sich sonnt.", 3),
 ("III", "Eine Mitschülerin sagt: „Die Blindschleiche ist eine Schlange.“ Nimm Stellung.", 3),
],
"04-voegel": [
 ("I", "Beschreibe den Unterschied zwischen Konturfedern und Daunenfedern.", 3),
 ("I", "Nenne vier Merkmale, die Vögel leicht machen.", 4),
 ("II", "Erkläre an drei Beispielen, wie die Schnabelform an die Nahrung angepasst ist.", 5),
 ("II", "Untersuche eine Feder mit der Lupe und fertige eine biologische Zeichnung an.", 0),
 ("III", "Im Winter plustern sich Vögel auf. Erkläre, warum ihnen das hilft.", 3),
],
"05-saeugetiere": [
 ("I", "Nenne die Merkmale der Säugetiere.", 4),
 ("II", "Erkläre am Beispiel von Maulwurf, Fledermaus und Delfin, wie Säugetiere an ihren Lebensraum angepasst sind.", 6),
 ("II", "Erkläre, warum gleichwarme Tiere mehr Nahrung brauchen als wechselwarme Tiere gleicher Größe.", 4),
 ("II", "Ordne zu und begründe mit Merkmalen: Wal, Pinguin, Blindschleiche, Salamander, Hai.", 5),
 ("III", "Das Schnabeltier legt Eier. Beurteile, ob es trotzdem ein Säugetier ist.", 3),
],
}

UEBUNGEN = [
{
"slug": "r3-klassen-sortieren",
"titel": "Sortieren: Welche Wirbeltierklasse?",
"kurz": "Tiere den fünf Klassen zuordnen",
"typ": "sortieren",
"anleitung": "Ordne jedes Tier seiner Wirbeltierklasse zu. Achtung, ein paar Tiere sind knifflig!",
"daten": {"kategorien": ["Fische", "Amphibien", "Reptilien", "Vögel", "Säugetiere"], "eintraege": [
 {"text": "Forelle", "kategorie": "Fische"},
 {"text": "Hai", "kategorie": "Fische"},
 {"text": "Grasfrosch", "kategorie": "Amphibien"},
 {"text": "Feuersalamander", "kategorie": "Amphibien"},
 {"text": "Zauneidechse", "kategorie": "Reptilien"},
 {"text": "Blindschleiche", "kategorie": "Reptilien"},
 {"text": "Pinguin", "kategorie": "Vögel"},
 {"text": "Amsel", "kategorie": "Vögel"},
 {"text": "Delfin", "kategorie": "Säugetiere"},
 {"text": "Fledermaus", "kategorie": "Säugetiere"}
]}
},
{
"slug": "r3-frosch-reihenfolge",
"titel": "Reihenfolge: Vom Laich zum Frosch",
"kurz": "Die Metamorphose ordnen",
"typ": "reihenfolge",
"anleitung": "Bringe die Entwicklungsschritte des Frosches in die richtige Reihenfolge.",
"daten": {"schritte": [
 "Das Weibchen legt Laich ins Wasser.",
 "Kaulquappen mit Außenkiemen schlüpfen.",
 "Die Hinterbeine wachsen.",
 "Die Vorderbeine wachsen, und Lungen entstehen.",
 "Der Schwanz wird immer kleiner.",
 "Der junge Frosch geht an Land."
]}
},
{
"slug": "r3-fisch-lueckentext",
"titel": "Lückentext: Fische",
"kurz": "Angepasstheit an das Leben im Wasser",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Fische haben eine [[Stromlinienform]]. Ihre Haut ist mit [[Schuppen]] und Schleim bedeckt. Mit der [[Schwanzflosse]] treiben sie sich an. Mit der gasgefüllten [[Schwimmblase]] können sie im Wasser schweben. Wasserbewegungen spüren sie mit der [[Seitenlinie]].</p><p>Fische atmen mit [[Kiemen]]. Das Wasser strömt unter dem [[Kiemendeckel]] wieder hinaus. Ihre Körpertemperatur hängt vom Wasser ab: Sie sind [[wechselwarm]].</p>"}
},
{
"slug": "r3-schnabel-zuordnen",
"titel": "Zuordnen: Schnabel und Nahrung",
"kurz": "Welcher Schnabel passt zu welcher Nahrung?",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Vogel die Nahrung, zu der sein Schnabel passt.",
"daten": {"paare": [
 {"links": "Specht (Meißelschnabel)", "rechts": "Insektenlarven im Holz"},
 {"links": "Gimpel (Kegelschnabel)", "rechts": "Samen und Körner"},
 {"links": "Mäusebussard (Hakenschnabel)", "rechts": "Mäuse und andere kleine Tiere"},
 {"links": "Stockente (Seihschnabel)", "rechts": "Pflanzenteile und Kleintiere aus dem Wasser"},
 {"links": "Rotkehlchen (Pinzettenschnabel)", "rechts": "Insekten, Spinnen und Würmer"}
]}
},
{
"slug": "r3-temperatur-sortieren",
"titel": "Sortieren: Wechselwarm oder gleichwarm?",
"kurz": "Tiere nach ihrer Körpertemperatur ordnen",
"typ": "sortieren",
"anleitung": "Ist das Tier wechselwarm oder gleichwarm? Ordne zu und prüfe.",
"daten": {"kategorien": ["wechselwarm", "gleichwarm"], "eintraege": [
 {"text": "Karpfen", "kategorie": "wechselwarm"},
 {"text": "Erdkröte", "kategorie": "wechselwarm"},
 {"text": "Ringelnatter", "kategorie": "wechselwarm"},
 {"text": "Schildkröte", "kategorie": "wechselwarm"},
 {"text": "Igel", "kategorie": "gleichwarm"},
 {"text": "Meise", "kategorie": "gleichwarm"},
 {"text": "Wal", "kategorie": "gleichwarm"},
 {"text": "Mensch", "kategorie": "gleichwarm"}
]}
},
{
"slug": "r3-quiz",
"titel": "Quiz: Wirbeltiere",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Womit atmen Fische?", "optionen": ["mit Kiemen", "mit Lungen", "nur über die Haut", "mit Luftsäcken"], "richtig": 0, "erklaerung": "Sie nehmen Sauerstoff aus dem Wasser auf."},
 {"frage": "Wozu dient die Schwimmblase?", "optionen": ["zum Schweben, Steigen und Sinken", "zum Atmen", "zur Verdauung", "zum Hören"], "richtig": 0, "erklaerung": "Sie ist mit Gas gefüllt."},
 {"frage": "Wie heißt das Sinnesorgan, mit dem Fische Wasserbewegungen spüren?", "optionen": ["Seitenlinie", "Kiemendeckel", "Schwanzflosse", "Schwimmblase"], "richtig": 0, "erklaerung": "Sie liegt an den Körperseiten."},
 {"frage": "Wie nennt man die Umwandlung von der Kaulquappe zum Frosch?", "optionen": ["Metamorphose", "Häutung", "Befruchtung", "Winterstarre"], "richtig": 0, "erklaerung": "Metamorphose heißt Umwandlung."},
 {"frage": "Warum brauchen Frösche eine feuchte Haut?", "optionen": ["Sie atmen auch über die Haut.", "Damit sie besser schwimmen.", "Damit sie nicht frieren.", "Damit sie leuchten."], "richtig": 0, "erklaerung": "Hautatmung funktioniert nur bei feuchter Haut."},
 {"frage": "Was bedeutet wechselwarm?", "optionen": ["Die Körpertemperatur hängt von der Umgebung ab.", "Das Tier wechselt im Winter das Fell.", "Das Tier ist immer warm.", "Das Tier wechselt den Lebensraum."], "richtig": 0, "erklaerung": "Fische, Amphibien und Reptilien sind wechselwarm."},
 {"frage": "Womit ist die Haut von Reptilien bedeckt?", "optionen": ["mit Hornschuppen", "mit Federn", "mit Schleim", "mit Fell"], "richtig": 0, "erklaerung": "Sie schützen vor dem Austrocknen."},
 {"frage": "Die Blindschleiche ist …", "optionen": ["eine Eidechse ohne Beine.", "eine Schlange.", "ein Wurm.", "ein Amphib."], "richtig": 0, "erklaerung": "Sie hat zum Beispiel Augenlider, Schlangen nicht."},
 {"frage": "Welche Federn halten den Vogel warm?", "optionen": ["Daunenfedern", "Schwungfedern", "Schwanzfedern", "Konturfedern"], "richtig": 0, "erklaerung": "Zwischen ihnen ist viel Luft eingeschlossen."},
 {"frage": "Welcher Vogel hat einen Hakenschnabel?", "optionen": ["Mäusebussard", "Specht", "Stockente", "Gimpel"], "richtig": 0, "erklaerung": "Damit zerreißt er Fleisch."},
 {"frage": "Was haben alle Säugetiere gemeinsam?", "optionen": ["Die Jungen werden mit Milch gesäugt.", "Sie leben alle an Land.", "Sie legen alle Eier.", "Sie atmen alle mit Kiemen."], "richtig": 0, "erklaerung": "Daher kommt der Name Säugetier."},
 {"frage": "Zu welcher Klasse gehört der Delfin?", "optionen": ["Säugetiere", "Fische", "Amphibien", "Reptilien"], "richtig": 0, "erklaerung": "Er atmet mit Lungen und säugt seine Jungen."}
]}
},
]

TRAINING = [
{
"slug": "r3-fachbegriffe",
"titel": "Fachbegriffe: Wirbeltiere",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Kiemen", "rechts": "Atmungsorgan, das Sauerstoff aus dem Wasser aufnimmt"},
 {"links": "Schwimmblase", "rechts": "gasgefülltes Organ zum Schweben im Wasser"},
 {"links": "Laich", "rechts": "Eier von Fischen und Amphibien im Wasser"},
 {"links": "Metamorphose", "rechts": "Umwandlung von der Larve zum erwachsenen Tier"},
 {"links": "Hautatmung", "rechts": "Sauerstoffaufnahme über die feuchte Haut"},
 {"links": "Hornschuppen", "rechts": "trockene Körperbedeckung der Reptilien"},
 {"links": "Daunenfeder", "rechts": "weiche Feder, die warm hält"},
 {"links": "wechselwarm", "rechts": "Körpertemperatur hängt von der Umgebung ab"},
 {"links": "gleichwarm", "rechts": "Körpertemperatur bleibt immer etwa gleich"},
 {"links": "angepasst", "rechts": "Körperbau passt zu Lebensraum oder Nahrung"}
]}
},
{
"slug": "r3-schreiben",
"titel": "Schreibtraining: Wirbeltierklassen vergleichen",
"kurz": "Unterschiede erklären und begründen",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Vergleiche Amphibien und Reptilien. Erkläre, warum Reptilien besser an das Leben an Land angepasst sind.",
  "hinweis": "Tipp: Vergleiche Haut, Atmung und Fortpflanzung.",
  "minWoerter": 40,
  "checkliste": ["Ich habe die Haut verglichen.", "Ich habe die Atmung verglichen.", "Ich habe die Fortpflanzung verglichen.", "Ich habe erklärt, warum Reptilien unabhängiger vom Wasser sind.", "Ich habe erwähnt, dass beide wechselwarm sind."],
  "muster": "Amphibien haben eine dünne, feuchte Haut, über die sie auch atmen. Reptilien haben dagegen eine trockene Haut mit Hornschuppen, die sie vor dem Austrocknen schützt. Amphibien legen ihren Laich ins Wasser, und die Kaulquappen leben dort und atmen mit Kiemen. Reptilien legen Eier mit fester Schale an Land. Deshalb sind Reptilien nicht auf Wasser angewiesen und können sogar in trockenen Gebieten leben. Beide Klassen sind wechselwarm."},
 {"frage": "Erkläre den Unterschied zwischen wechselwarmen und gleichwarmen Tieren. Nutze die Eidechse und die Maus als Beispiel.",
  "hinweis": "Tipp: Gehe auf die Körpertemperatur, das Verhalten und den Nahrungsbedarf ein.",
  "minWoerter": 40,
  "checkliste": ["Ich habe erklärt, was wechselwarm bedeutet.", "Ich habe erklärt, was gleichwarm bedeutet.", "Ich habe das Verhalten der Eidechse beschrieben.", "Ich habe den Nahrungsbedarf erwähnt."],
  "muster": "Bei wechselwarmen Tieren wie der Eidechse hängt die Körpertemperatur von der Umgebung ab. Morgens ist die Eidechse kalt und langsam. Sie sonnt sich, bis sie warm genug ist, um zu jagen. Wird es kalt, fällt sie in Winterstarre. Gleichwarme Tiere wie die Maus haben immer etwa die gleiche Körpertemperatur von 37 Grad. Sie sind auch bei Kälte aktiv. Dafür müssen sie aber viel fressen, weil sie ständig Wärme erzeugen."}
]}
},
]

# ---------------------------------------------------------------- Modell 1: Schwimmblase
SCHWIMMBLASE = f"""
<p class="lead">Mit dem Regler füllst du die Schwimmblase des Fisches mit mehr oder weniger Gas. Beobachte, was passiert.</p>
<div class="modell" id="sb">
  <svg id="sb-bild" class="ill" viewBox="0 0 640 360" role="img" aria-label="Aquarium mit einem Fisch, der je nach Füllung der Schwimmblase steigt, schwebt oder sinkt">
    <rect class="f-blau-weich" x="10" y="10" width="620" height="340" rx="10"/>
    <path class="s2" fill="none" d="M10 40 C 120 30, 220 50, 320 40 C 420 30, 520 50, 630 40"/>
    <path class="f-sand" d="M10 320 C 160 300, 300 330, 630 310 V 350 H 10 Z"/>
    {Z.blatt(90, 280, 1.2, -10)}{Z.blatt(560, 270, 1.4, 12)}
    <g id="sb-fisch">{Z3.fisch_gross(0, 0, 0.62)}<ellipse id="sb-blase" class="s f-weiss" cx="-10" cy="4" rx="40" ry="14"/></g>
    <g id="sb-pfeil"></g>
  </svg>
  <div class="modell-steuerung"><label for="sb-gas">Gas in der Schwimmblase: <strong id="sb-gas-t"></strong></label><input type="range" id="sb-gas" min="0" max="100" value="50" class="breit-regler"></div>
  <div class="schritt-text" aria-live="polite"><p id="sb-text"></p></div>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Finde die Füllung, bei der der Fisch im Wasser schwebt.</li>
  <li>Beschreibe, was passiert, wenn der Fisch mehr Gas in die Schwimmblase gibt, und was, wenn er Gas herauslässt.</li>
  <li>Haie haben keine Schwimmblase. Stelle eine Vermutung auf, was sie tun müssen, um nicht zu sinken.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Ein echter Fisch verändert die Gasmenge langsam über das Blut. Das Modell zeigt nur das Prinzip: Mehr Gas macht den Fisch leichter als das Wasser, weniger Gas schwerer. Schwimmbewegungen sind nicht berücksichtigt.</p>
"""

# ---------------------------------------------------------------- Modell 2: Temperatur
TEMPERATUR = f"""
<p class="lead">Stelle die Außentemperatur ein. Vergleiche, wie es der wechselwarmen Eidechse und der gleichwarmen Maus geht.</p>
<div class="modell" id="tm">
  <div class="tm-flaeche">
    <figure class="tm-tier"><svg class="ill" viewBox="-80 -50 160 100" aria-hidden="true">{Z.eidechse(0, 0, 1.0)}</svg>
      <figcaption><strong>Eidechse</strong> (wechselwarm)</figcaption>
      <div class="tm-balken"><span>Körpertemperatur</span><div class="tm-leiste"><div id="tm-e-temp"></div></div><b id="tm-e-temp-t"></b></div>
      <div class="tm-balken"><span>Aktivität</span><div class="tm-leiste"><div id="tm-e-akt" class="gruen"></div></div><b id="tm-e-akt-t"></b></div>
      <div class="tm-balken"><span>Futterbedarf</span><div class="tm-leiste"><div id="tm-e-fut" class="gelb"></div></div><b id="tm-e-fut-t"></b></div>
    </figure>
    <figure class="tm-tier"><svg class="ill" viewBox="-80 -50 160 100" aria-hidden="true">{Z.maus(0, 0, 1.0)}</svg>
      <figcaption><strong>Maus</strong> (gleichwarm)</figcaption>
      <div class="tm-balken"><span>Körpertemperatur</span><div class="tm-leiste"><div id="tm-m-temp"></div></div><b id="tm-m-temp-t"></b></div>
      <div class="tm-balken"><span>Aktivität</span><div class="tm-leiste"><div id="tm-m-akt" class="gruen"></div></div><b id="tm-m-akt-t"></b></div>
      <div class="tm-balken"><span>Futterbedarf</span><div class="tm-leiste"><div id="tm-m-fut" class="gelb"></div></div><b id="tm-m-fut-t"></b></div>
    </figure>
  </div>
  <div class="modell-steuerung"><label for="tm-luft">Außentemperatur: <strong id="tm-luft-t"></strong></label><input type="range" id="tm-luft" min="-5" max="35" value="20" class="breit-regler"></div>
  <div class="schritt-text" aria-live="polite"><p id="tm-text"></p></div>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Stelle 30 °C, 15 °C und 0 °C ein. Lege eine Tabelle an: Körpertemperatur, Aktivität und Futterbedarf von Eidechse und Maus.</li>
  <li>Erkläre, warum die Maus im Winter viel fressen muss und die Eidechse gar nichts.</li>
  <li>Beurteile: Welche Vorteile und welche Nachteile hat es, gleichwarm zu sein?</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Werte sind vereinfacht und gerundet. In der Sonne wird eine Eidechse wärmer als die Luft, im Schatten nicht. Mäuse legen im Winter Vorräte an und suchen geschützte Nester, das zeigt das Modell nicht.</p>
"""

MODELLE = [
 {"slug": "schwimmblase-modell", "titel": "Modell: Die Schwimmblase", "kurz": "Steigen, schweben und sinken", "inhalt": SCHWIMMBLASE, "skripte": ["assets/reihe3.js"]},
 {"slug": "temperatur-modell", "titel": "Modell: Wechselwarm oder gleichwarm?", "kurz": "Eidechse und Maus bei verschiedenen Temperaturen", "inhalt": TEMPERATUR, "skripte": ["assets/reihe3.js"]},
]
