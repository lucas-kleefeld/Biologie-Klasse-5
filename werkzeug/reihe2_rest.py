"""Reihe 2: Aufgaben, Übungen und Modellseiten."""
import json
import itertools
import zeichnungen as Z
import zeichnungen2 as Z2

KOPFTEXT = "Wie aus dem Wolf der Hund wurde, wie Hund und Katze jagen, wie Rind, Schwein und Huhn leben und was artgerechte Haltung bedeutet."
TRAINING_TEXT = "Wiederhole die wichtigsten Inhalte der Reihe: Fachbegriffe und das Vergleichen in ganzen Sätzen."

AUFGABEN = {
"01-vom-wolf-zum-hund": [
 ("I", "Beschreibe, wie Wölfe im Rudel zusammenleben.", 4),
 ("I", "Erkläre den Begriff Haustier.", 2),
 ("II", "Erkläre, wie aus dem Wolf der Hund wurde. Verwende die Begriffe Zucht und Generation.", 5),
 ("II", "Ordne Hunderassen ihren Aufgaben zu: Schäferhund, Dackel, Bernhardiner, Labrador als Blindenhund. Recherchiere, wenn nötig.", 4),
 ("III", "Ein Mitschüler sagt: „Ein Chihuahua und eine Dogge können nicht zur selben Tierart gehören.“ Nimm Stellung.", 4),
],
"02-der-hund": [
 ("I", "Nenne die vier Zahnarten im Gebiss des Hundes und ihre Aufgaben.", 4),
 ("I", "Beschreibe, woran man einen freundlichen, einen ängstlichen und einen drohenden Hund erkennt.", 5),
 ("II", "Erkläre, warum der Hund ein Hetzjäger ist. Beziehe seinen Körperbau ein.", 4),
 ("II", "Erkläre, warum Hunde bei der Polizei und bei der Bergrettung eingesetzt werden.", 3),
 ("III", "Stellt in einem Rollenspiel dar, wie man sich richtig verhält, wenn ein fremder Hund auf einen zukommt.", 0),
],
"03-die-katze": [
 ("I", "Beschreibe, wie eine Katze auf Mäusejagd geht.", 4),
 ("I", "Nenne fünf Merkmale, die die Katze zu einer guten Jägerin machen.", 5),
 ("II", "Vergleiche Hund und Katze in einer Tabelle: Vorfahre, Jagdweise, Krallen, wichtigster Sinn, Zusammenleben.", 6),
 ("II", "Erkläre, warum Katzenaugen im Dunkeln leuchten, wenn Licht hineinfällt.", 3),
 ("III", "Beurteile, ob es sinnvoll ist, einer Katze die Krallen zu schneiden.", 3),
],
"04-nutztiere": [
 ("I", "Nenne die Vorfahren von Rind, Schwein und Huhn.", 3),
 ("I", "Beschreibe das Gebiss des Rindes.", 3),
 ("II", "Erkläre mithilfe der Abbildung, was beim Wiederkäuen passiert.", 5),
 ("II", "Vergleiche das Gebiss von Hund und Rind und erkläre die Unterschiede mit der Nahrung.", 5),
 ("II", "Schweine wühlen und suhlen sich. Erkläre, wozu das gut ist.", 3),
 ("III", "Eine Legehenne legt etwa 300 Eier im Jahr, ein Wildhuhn nur wenige. Erkläre den Unterschied und überlege, was das für die Henne bedeuten könnte.", 4),
],
"05-artgerechte-haltung": [
 ("I", "Erkläre, was artgerechte Haltung bedeutet.", 3),
 ("I", "Nenne die vier Haltungsformen bei Hühnern und ihre Kennziffer.", 4),
 ("II", "Untersucht Eierkartons im Supermarkt oder zu Hause. Notiert die Codes und findet heraus, wie die Hühner gehalten wurden.", 0),
 ("II", "Erstelle einen Steckbrief für ein Haustier deiner Wahl: Was braucht es für eine artgerechte Haltung?", 0),
 ("III", "Eier aus Bodenhaltung sind billiger als Bio-Eier. Beurteile, welche Eier du kaufen würdest, und begründe.", 4),
],
}

UEBUNGEN = [
{
"slug": "r2-gebiss-zuordnen",
"titel": "Zuordnen: Zähne und ihre Aufgaben",
"kurz": "Fleischfresser- und Pflanzenfressergebiss",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Zahn die passende Aufgabe. Prüfen kannst du, wenn alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Fangzahn (Hund)", "rechts": "packt und hält die Beute fest"},
 {"links": "Reißzahn (Hund)", "rechts": "zerschneidet Fleisch wie eine Schere"},
 {"links": "Schneidezahn (Hund)", "rechts": "nagt Fleisch von Knochen"},
 {"links": "Hornplatte (Rind)", "rechts": "ersetzt im Oberkiefer die Schneidezähne"},
 {"links": "Mahlzahn (Rind)", "rechts": "zerreibt Gras mit breiter, gefalteter Kaufläche"}
]}
},
{
"slug": "r2-hund-katze-sortieren",
"titel": "Sortieren: Hund oder Katze?",
"kurz": "Merkmale dem richtigen Tier zuordnen",
"typ": "sortieren",
"anleitung": "Passt das Merkmal zum Hund, zur Katze oder zu beiden? Ordne zu und prüfe.",
"daten": {"kategorien": ["Hund", "Katze", "beide"], "eintraege": [
 {"text": "Hetzjäger", "kategorie": "Hund"},
 {"text": "stammt vom Wolf ab", "kategorie": "Hund"},
 {"text": "Krallen können nicht eingezogen werden", "kategorie": "Hund"},
 {"text": "lebt in der Natur im Rudel", "kategorie": "Hund"},
 {"text": "Schleichjäger", "kategorie": "Katze"},
 {"text": "einziehbare Krallen", "kategorie": "Katze"},
 {"text": "Pupille wird bei Licht zum schmalen Schlitz", "kategorie": "Katze"},
 {"text": "meist Einzelgänger", "kategorie": "Katze"},
 {"text": "Zehengänger", "kategorie": "beide"},
 {"text": "Fleischfressergebiss mit Fangzähnen", "kategorie": "beide"}
]}
},
{
"slug": "r2-wiederkaeuer-reihenfolge",
"titel": "Reihenfolge: Der Weg des Grases im Rind",
"kurz": "Wiederkäuen Schritt für Schritt",
"typ": "reihenfolge",
"anleitung": "Bringe die Schritte in die richtige Reihenfolge. Beginne mit dem Abreißen des Grases.",
"daten": {"schritte": [
 "Das Rind reißt mit Zunge und Hornplatte Gras ab.",
 "Es schluckt das Gras fast unzerkaut in den Pansen.",
 "Im Pansen zersetzen Bakterien das Gras.",
 "Der Futterbrei wird ins Maul zurückgewürgt und gründlich gekaut.",
 "Der Brei gelangt über Blättermagen und Labmagen in den Darm."
]}
},
{
"slug": "r2-nutztiere-lueckentext",
"titel": "Lückentext: Nutztiere",
"kurz": "Rind, Schwein und Huhn",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Das Rind stammt vom [[Auerochsen]] ab. Es ist ein [[Pflanzenfresser]] und hat im Oberkiefer eine [[Hornplatte]] statt Schneidezähnen. Weil es das Futter ein zweites Mal kaut, nennt man es [[Wiederkäuer]]. Der größte Magenabschnitt heißt [[Pansen]].</p><p>Das Hausschwein stammt vom [[Wildschwein]] ab. Es ist ein [[Allesfresser]] und wühlt mit seinem [[Rüssel]] im Boden. Das Haushuhn stammt vom [[Bankivahuhn]] ab.</p>"}
},
{
"slug": "r2-eiercode-zuordnen",
"titel": "Zuordnen: Was verrät der Eiercode?",
"kurz": "Kennziffern und Haltungsformen",
"typ": "zuordnen",
"anleitung": "Ordne jedem Code die passende Haltungsform zu.",
"daten": {"paare": [
 {"links": "0-DE-…", "rechts": "ökologische Haltung (Bio)"},
 {"links": "1-DE-…", "rechts": "Freilandhaltung mit Auslauf"},
 {"links": "2-DE-…", "rechts": "Bodenhaltung im Stall ohne Auslauf"},
 {"links": "3-…", "rechts": "Käfighaltung"}
]}
},
{
"slug": "r2-quiz",
"titel": "Quiz: Haustiere und Nutztiere",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Von welchem Tier stammt der Hund ab?", "optionen": ["vom Wolf", "vom Fuchs", "vom Schakal", "von der Hyäne"], "richtig": 0, "erklaerung": "Alle Hunderassen stammen vom Wolf ab."},
 {"frage": "Was versteht man unter Zucht?", "optionen": ["Nur ausgewählte Tiere bekommen Junge.", "Tiere werden gefüttert.", "Tiere werden in der Wildnis ausgesetzt.", "Tiere werden gezählt."], "richtig": 0, "erklaerung": "So verändern sich die Tiere über viele Generationen."},
 {"frage": "Welcher Zahn zerschneidet beim Hund das Fleisch?", "optionen": ["der Reißzahn", "der Schneidezahn", "die Hornplatte", "der Mahlzahn"], "richtig": 0, "erklaerung": "Reißzähne arbeiten wie eine Schere."},
 {"frage": "Was ist der wichtigste Sinn des Hundes?", "optionen": ["der Geruchssinn", "der Geschmackssinn", "der Tastsinn", "der Gleichgewichtssinn"], "richtig": 0, "erklaerung": "Hunde haben viel mehr Riechzellen als wir."},
 {"frage": "Ein Hund legt die Ohren an und klemmt den Schwanz ein. Was zeigt er?", "optionen": ["Angst", "Freude", "Hunger", "Müdigkeit"], "richtig": 0, "erklaerung": "Er macht sich klein und unsichtbar."},
 {"frage": "Wie jagt die Katze?", "optionen": ["Sie schleicht sich an und lauert.", "Sie hetzt die Beute über weite Strecken.", "Sie jagt im Rudel.", "Sie gräbt die Beute aus."], "richtig": 0, "erklaerung": "Sie ist eine Schleichjägerin."},
 {"frage": "Warum zieht die Katze beim Gehen die Krallen ein?", "optionen": ["Sie bleiben scharf und sie läuft lautlos.", "Damit sie schneller rennen kann.", "Weil die Krallen sonst abfallen.", "Weil sie keine Krallen braucht."], "richtig": 0, "erklaerung": "Zum Zupacken fährt sie die Krallen aus."},
 {"frage": "Was hat das Rind im Oberkiefer statt Schneidezähnen?", "optionen": ["eine Hornplatte", "Fangzähne", "Reißzähne", "gar nichts"], "richtig": 0, "erklaerung": "Gegen die Hornplatte drückt es das Gras mit den unteren Schneidezähnen."},
 {"frage": "Wie heißt der größte Magenabschnitt des Rindes?", "optionen": ["Pansen", "Labmagen", "Netzmagen", "Blättermagen"], "richtig": 0, "erklaerung": "Dort zersetzen Bakterien das Gras."},
 {"frage": "Von welchem Tier stammt das Hausschwein ab?", "optionen": ["vom Wildschwein", "vom Nilpferd", "vom Auerochsen", "vom Dachs"], "richtig": 0, "erklaerung": "Wildschweine leben auch heute noch in unseren Wäldern."},
 {"frage": "Was bedeutet die 1 vorne im Eiercode?", "optionen": ["Freilandhaltung", "Bio-Haltung", "Bodenhaltung", "Käfighaltung"], "richtig": 0, "erklaerung": "0 Bio, 1 Freiland, 2 Boden, 3 Käfig."},
 {"frage": "Was gehört zu einer artgerechten Haltung?", "optionen": ["Das Tier kann seine natürlichen Bedürfnisse ausleben.", "Das Tier bekommt möglichst viel Futter.", "Das Tier lebt allein in einem kleinen Käfig.", "Das Tier wird nur am Wochenende versorgt."], "richtig": 0, "erklaerung": "Dazu gehören Platz, Bewegung, Artgenossen und Pflege."}
]}
},
]

UEBUNGSTEST = {
"slug": "r2-uebungstest",
"titel": "Übungstest: Hunde und Katzen",
"kurz": "Teste dich wie im echten Test, mit vier Teilen",
"typ": "test",
"anleitung": "Bearbeite alle vier Teile wie in einem echten Test, am besten ohne nachzuschauen. Erst wenn du alles bearbeitet hast, kannst du den Test unten auswerten. Danach siehst du, was richtig ist, und kannst dir bei jedem Teil die Lösung ansehen.",
"teile": [
 {"titel": "Beantworte die Fragen", "punkte": 8, "typ": "lueckentext", "daten": {"wortspeicher": False, "text":
  "<ol class='test-fragen'>"
  "<li>Von welchem Wildtier stammt der Hund ab? [[Wolf|vom Wolf|dem Wolf|Wölfe]]</li>"
  "<li>Als welche Art von Jäger bezeichnet man den Hund? [[Hetzjäger|Hetzjaeger|Ausdauerjäger|als Hetzjäger]]</li>"
  "<li>Als welche Art von Jäger bezeichnet man die Katze? [[Schleichjäger|Lauerjäger|Schleichjägerin|Lauerjägerin|Schleichjaeger|Lauerjaeger|als Schleichjäger|als Lauerjäger]]</li>"
  "<li>Welcher Sinn ist beim Hund am besten ausgeprägt? [[Geruchssinn|Riechen|die Nase|Nase|Geruch|der Geruchssinn]]</li>"
  "<li>Nenne einen Sinn, der bei der Katze besonders gut ausgeprägt ist. [[Sehsinn|Augen|Sehen|Gehör|Ohren|Hören|Tastsinn|Schnurrhaare|Tasthaare|Hörsinn]]</li>"
  "<li>Wie heißt eine Gruppe von Wölfen, die zusammen lebt und jagt? [[Rudel|ein Rudel|Wolfsrudel]]</li>"
  "<li>Wie nennt man die Tiere, die diese Gruppe anführen? [[Leittiere|Leittier|Elterntiere|Eltern|die Eltern|Elternpaar|die Leittiere]]</li>"
  "<li>Nenne eine Aufgabe, die Hunde für Menschen übernehmen. [[Blindenführhund|Blindenhund|Rettungshund|Polizeihund|Spürhund|Hütehund|Wachhund|Jagdhund|Drogenspürhund|Therapiehund|Assistenzhund|Schafe hüten|Haus bewachen|bewachen|Blinde führen|Verschüttete finden|Drogen finden|jagen|Jagd|hüten|Spurensuche|Lawinenhund]]</li>"
  "</ol>"}},
 {"titel": "Körpersprache: Welche Stimmung zeigt welcher Hund?", "punkte": 4, "typ": "zuordnen", "figur": "koerpersprache_test", "daten": {"paare": [
  {"links": "Hund A", "rechts": "drohend (Überlegenheit)"},
  {"links": "Hund B", "rechts": "entspannt"},
  {"links": "Hund C", "rechts": "ängstlich (Furcht)"},
  {"links": "Hund D", "rechts": "freundlich und verspielt"}]}},
 {"titel": "Richtig oder falsch?", "punkte": 12, "typ": "sortieren", "daten": {"kategorien": ["richtig", "falsch"], "eintraege": [
  {"text": "Der Tiger ist die größte lebende Katze.", "kategorie": "richtig"},
  {"text": "Die Hauskatze stammt von der afrikanischen Falbkatze ab.", "kategorie": "richtig"},
  {"text": "Der Gepard ist das schnellste Landtier.", "kategorie": "richtig"},
  {"text": "Im Dunkeln wird die Pupille der Katze groß und rund.", "kategorie": "richtig"},
  {"text": "Mit ihren Schnurrhaaren kann die Katze tasten.", "kategorie": "richtig"},
  {"text": "Fuchs und Schakal gehören zur Familie der Hunde.", "kategorie": "richtig"},
  {"text": "Bei hellem Licht wird die Pupille der Katze groß und rund.", "kategorie": "falsch"},
  {"text": "Katzen verfolgen ihre Beute über weite Strecken, bis sie erschöpft ist.", "kategorie": "falsch"},
  {"text": "Löwen leben wie Hauskatzen meistens allein.", "kategorie": "falsch"},
  {"text": "Hunde können ihre Krallen einziehen.", "kategorie": "falsch"},
  {"text": "Die Hauskatze stammt vom Luchs ab.", "kategorie": "falsch"},
  {"text": "Ein wedelnder Schwanz bedeutet beim Hund immer Freude.", "kategorie": "falsch"}]}},
 {"titel": "Das Gebiss des Hundes: Schreibe die Namen der Zähne auf", "punkte": 4, "typ": "lueckentext", "figur": "gebiss_test", "daten": {"wortspeicher": False, "text":
  "<ol class='test-fragen'>"
  "<li>Zahn 1: [[Fangzahn|Fangzähne|Eckzahn|Eckzähne|Fangzaehne|Eckzaehne]]</li>"
  "<li>Zahn 2: [[Backenzähne|Backenzahn|Backenzaehne|Mahlzähne|Mahlzahn]]</li>"
  "<li>Zahn 3: [[Schneidezähne|Schneidezahn|Schneidezaehne]]</li>"
  "<li>Zahn 4: [[Reißzahn|Reißzähne|Reisszahn|Reisszähne|Reisszaehne]]</li>"
  "</ol>"}},
],
"nachlesen": [("01-vom-wolf-zum-hund", "Vom Wolf zum Hund"), ("02-der-hund", "Der Hund"), ("03-die-katze", "Die Katze")],
}

TRAINING = [
UEBUNGSTEST,
{
"slug": "r2-fachbegriffe",
"titel": "Fachbegriffe: Haustiere und Nutztiere",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Rudel", "rechts": "Familiengruppe von Wölfen"},
 {"links": "Zucht", "rechts": "gezielte Auswahl der Tiere, die Junge bekommen"},
 {"links": "Haustier", "rechts": "vom Menschen gezüchtetes Tier, das mit ihm zusammenlebt"},
 {"links": "Nutztier", "rechts": "Tier, das zur Gewinnung von Milch, Fleisch oder Eiern gehalten wird"},
 {"links": "Hetzjäger", "rechts": "verfolgt die Beute, bis sie erschöpft ist"},
 {"links": "Schleichjäger", "rechts": "schleicht sich an und lauert der Beute auf"},
 {"links": "Zehengänger", "rechts": "läuft nur auf den Zehen"},
 {"links": "Wiederkäuer", "rechts": "würgt das Futter hoch und kaut es ein zweites Mal"},
 {"links": "Allesfresser", "rechts": "frisst Pflanzen und Tiere"},
 {"links": "artgerecht", "rechts": "so, dass ein Tier seine natürlichen Bedürfnisse ausleben kann"}
]}
},
{
"slug": "r2-schreiben",
"titel": "Schreibtraining: Vergleichen in ganzen Sätzen",
"kurz": "Hund und Katze vergleichen, Haltung beurteilen",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Vergleiche Hund und Katze. Nenne zwei Gemeinsamkeiten und drei Unterschiede.",
  "hinweis": "Tipp: Nutze Wörter wie „beide“, „im Gegensatz zu“ und „während“.",
  "minWoerter": 40,
  "checkliste": ["Ich habe zwei Gemeinsamkeiten genannt.", "Ich habe die Jagdweise verglichen.", "Ich habe die Krallen verglichen.", "Ich habe einen weiteren Unterschied genannt.", "Ich habe Vergleichswörter verwendet."],
  "muster": "Hund und Katze sind beide Zehengänger und haben ein Fleischfressergebiss mit langen Fangzähnen. Im Gegensatz zur Katze ist der Hund ein Hetzjäger, der seine Beute über weite Strecken verfolgt. Die Katze ist dagegen eine Schleichjägerin, die lauert und plötzlich zuspringt. Die Katze kann ihre Krallen einziehen, während der Hund das nicht kann. Außerdem lebt der Hund wie der Wolf im Rudel, die Katze ist meist eine Einzelgängerin."},
 {"frage": "Erkläre, was artgerechte Haltung bei Hühnern bedeutet, und beurteile die Bodenhaltung.",
  "hinweis": "Tipp: Überlege, welche natürlichen Verhaltensweisen Hühner haben.",
  "minWoerter": 40,
  "checkliste": ["Ich habe erklärt, was artgerecht bedeutet.", "Ich habe natürliche Verhaltensweisen von Hühnern genannt.", "Ich habe beschrieben, wie Bodenhaltung aussieht.", "Ich habe ein Urteil mit Begründung geschrieben."],
  "muster": "Artgerecht bedeutet, dass ein Tier seine natürlichen Bedürfnisse ausleben kann. Hühner scharren gern im Boden, picken, baden im Sand und schlafen auf Stangen. Bei der Bodenhaltung leben die Hühner in einem großen Stall mit Einstreu. Sie können scharren und sich bewegen, kommen aber nicht ins Freie. Ich finde die Bodenhaltung besser als die Käfighaltung, aber nicht ganz artgerecht, weil die Hühner keinen Auslauf und oft wenig Platz haben. Freiland- oder Biohaltung ist für die Hühner besser."}
]}
},
]

# ---------------------------------------------------------------- Modell 1: Körpersprache
OHREN = [("auf", "aufgestellt"), ("angelegt", "angelegt")]
SCHWANZ = [("hoch", "hoch, wedelnd"), ("mitte", "waagerecht"), ("eingeklemmt", "eingeklemmt")]
MAUL = [("zu", "geschlossen"), ("offen", "offen, locker"), ("zaehne", "Zähne zeigen")]
KOERPER = [("normal", "normal"), ("geduckt", "geduckt"), ("gestraeubt", "Nackenfell gesträubt")]

_POSEN = "".join(
    f'<template data-pose="{o}-{s}-{m}-{k}"><svg xmlns="http://www.w3.org/2000/svg">{Z2.hund_pose(o, s, m, k, "f-sand", 0, 0, 1.0)}</svg></template>'
    for (o, _), (s, _), (m, _), (k, _) in itertools.product(OHREN, SCHWANZ, MAUL, KOERPER))


def _wahl(name, titel, optionen):
    knoepfe = "".join(f'<button type="button" data-{name}="{w}" aria-pressed="{"true" if k == 0 else "false"}">{t}</button>' for k, (w, t) in enumerate(optionen))
    return f'<div class="ks-gruppe"><p class="ks-titel">{titel}</p><div class="wahl" role="group" aria-label="{titel}">{knoepfe}</div></div>'


KOERPERSPRACHE = f"""
<p class="lead">Stelle Ohren, Schwanz, Maul und Körperhaltung des Hundes ein. Das Modell zeigt dir, was der Hund damit ausdrückt und wie du dich verhalten solltest.</p>
<div class="modell" id="ks">
  <svg id="ks-bild" class="ill" viewBox="-130 -110 260 160" role="img" aria-label="Hund mit der eingestellten Körpersprache"></svg>
  <div class="ks-steuerung">
    {_wahl("ohren", "Ohren", OHREN)}{_wahl("schwanz", "Schwanz", SCHWANZ)}{_wahl("maul", "Maul", MAUL)}{_wahl("koerper", "Körper", KOERPER)}
  </div>
  <div class="schritt-text" aria-live="polite"><h3 id="ks-titel"></h3><p id="ks-text"></p><p id="ks-tipp" class="legende"></p></div>
</div>
<div hidden id="ks-vorlagen">{_POSEN}</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Stelle einen freundlichen, einen ängstlichen und einen drohenden Hund ein. Notiere jeweils, wie Ohren, Schwanz, Maul und Körper aussehen.</li>
  <li>Stelle einen Hund ein, der Angst hat und trotzdem die Zähne zeigt. Erkläre, warum so ein Hund besonders gefährlich sein kann.</li>
  <li>Schreibe drei Regeln für den sicheren Umgang mit fremden Hunden auf.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Hunde zeigen ihre Stimmung mit dem ganzen Körper, auch mit Blick, Lauten und Bewegungen. Ein einzelnes Signal kann täuschen: Auch ein aufgeregter oder angespannter Hund kann mit dem Schwanz wedeln. Rassen mit Schlappohren oder kurzem Schwanz zeigen manche Signale schwächer. Im Zweifel gilt: Abstand halten und die Besitzer fragen.</p>
"""

# ---------------------------------------------------------------- Modell 2: Gebisse
ZONEN = [
    ("hund", "schneide", "Schneidezähne", 58, 112, 34, 46, "Kleine, meißelförmige Zähne vorn im Maul. Mit ihnen nagt der Hund Fleischreste von Knochen."),
    ("hund", "fang", "Fangzähne", 90, 112, 20, 46, "Lange, spitze Zähne. Mit ihnen packt und hält der Hund seine Beute. Sie heißen auch Eckzähne."),
    ("hund", "reiss", "Reißzähne", 182, 112, 50, 46, "Große, scharfe Backenzähne mit Zacken. Sie greifen wie die Klingen einer Schere ineinander und zerschneiden Fleisch und Sehnen."),
    ("hund", "backen", "Backenzähne", 232, 112, 60, 46, "Mit den hinteren Backenzähnen zerbeißt der Hund kleinere Knochen und zerkleinert die Nahrung."),
    ("rind", "horn", "Hornplatte", 405, 108, 56, 22, "Im Oberkiefer hat das Rind keine Schneidezähne, sondern eine harte Hornplatte. Die unteren Schneidezähne drücken das Gras dagegen, die Zunge reißt es ab."),
    ("rind", "schneide", "Schneidezähne", 405, 132, 56, 22, "Nur im Unterkiefer. Zusammen mit der Hornplatte und der Zunge rupft das Rind Gras."),
    ("rind", "luecke", "Zahnlücke", 462, 112, 52, 46, "Hier hat das Rind keine Zähne. In dieser Lücke kann die Zunge das Futter gut hin und her bewegen."),
    ("rind", "mahl", "Mahlzähne", 515, 112, 132, 46, "Breite Zähne mit harten, gefalteten Kanten. Das Rind bewegt den Kiefer seitlich und zerreibt das zähe Gras wie zwischen zwei Mühlsteinen."),
]

GEBISS = f"""
<p class="lead">Tippe auf die markierten Bereiche im Gebiss von Hund und Rind. So erfährst du, welche Aufgabe die Zähne haben und warum sie so verschieden aussehen.</p>
<div class="modell" id="gb">
  <div class="gb-bild">
    {Z2.gebisse()}
    <svg class="gb-ueber" viewBox="0 0 700 270" xmlns="http://www.w3.org/2000/svg">
      {''.join(f'<rect class="gb-zone" data-zone="{t}-{k}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8" tabindex="0" role="button" aria-label="{n} ({"Hund" if t == "hund" else "Rind"})"/>' for t, k, n, x, y, w, h, _ in ZONEN)}
    </svg>
  </div>
  <div class="schritt-text" aria-live="polite"><h3 id="gb-titel">Tippe auf einen Bereich</h3><p id="gb-text">Die gestrichelten Rahmen zeigen dir, wo du tippen kannst.</p><p id="gb-stand" class="legende"></p></div>
</div>
<script type="application/json" id="gb-daten">{json.dumps({f"{t}-{k}": {"name": n, "tier": "Hund" if t == "hund" else "Rind", "text": tx} for t, k, n, x, y, w, h, tx in ZONEN}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Erkunde alle acht Bereiche. Lege eine Tabelle an: Zahnart, Tier, Aufgabe.</li>
  <li>Erkläre, warum das Rind keine Reißzähne und der Hund keine breiten Mahlzähne braucht.</li>
  <li>Schau dir die Zähne in deinem eigenen Mund im Spiegel an. Ist der Mensch eher Fleischfresser, Pflanzenfresser oder Allesfresser? Begründe.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Gebisse sind stark vereinfacht und nicht maßstabsgetreu. Die Zahl der Zähne stimmt nicht genau: Ein Hund hat zum Beispiel 42 Zähne, ein Rind 32.</p>
"""

# ---------------------------------------------------------------- Modell 3: Eiercode-Detektiv
LAENDER = {"DE": "Deutschland", "NL": "Niederlande", "AT": "Österreich", "FR": "Frankreich", "PL": "Polen", "BE": "Belgien", "IT": "Italien", "ES": "Spanien", "DK": "Dänemark"}
EIERCODE = f"""
<p class="lead">Jedes Ei im Laden trägt einen Code. Tippe einen Code ein oder wähle ein Beispiel, und der Eiercode-Detektiv entschlüsselt ihn für dich.</p>
<div class="modell" id="ec">
  <form class="code-form" id="ec-form">
    <label for="ec-feld">Eiercode:</label>
    <input id="ec-feld" type="text" autocomplete="off" spellcheck="false" placeholder="z. B. 1-DE-0512341">
    <button class="knopf klein" type="submit">Entschlüsseln</button>
  </form>
  <div class="wahl" role="group" aria-label="Beispiel wählen">
    {''.join(f'<button type="button" data-code="{c}" aria-pressed="false">{c}</button>' for c in ["0-DE-0356781", "1-DE-0512341", "2-NL-4012345", "3-PL-1234567"])}
  </div>
  <div class="schritt-text" id="ec-ergebnis" aria-live="polite"><p>Noch kein Code eingegeben.</p></div>
</div>
<script type="application/json" id="ec-daten">{json.dumps(LAENDER, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Entschlüssele die vier Beispielcodes. Ordne die Haltungsformen danach, wie viel Platz und Auslauf die Hühner haben.</li>
  <li>Sammelt Eiercodes aus dem Kühlschrank zu Hause oder im Supermarkt und entschlüsselt sie.</li>
  <li>Eier in Nudeln, Kuchen oder Keksen tragen keinen Code. Überlege, warum das für Tierfreunde ein Problem sein kann.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Der Detektiv prüft nur, ob der Code richtig aufgebaut ist. Ob es den Betrieb wirklich gibt, kann er nicht prüfen. Die Beispielcodes sind ausgedacht. Er kennt außerdem nur einige Länderkürzel.</p>
"""

MODELLE = [
 {"slug": "koerpersprache-modell", "titel": "Modell: Was will der Hund sagen?", "kurz": "Körpersprache einstellen und deuten", "inhalt": KOERPERSPRACHE, "skripte": ["assets/reihe2.js"]},
 {"slug": "gebiss-modell", "titel": "Modell: Gebisse vergleichen", "kurz": "Zähne von Hund und Rind erkunden", "inhalt": GEBISS, "skripte": ["assets/reihe2.js"]},
 {"slug": "eiercode-modell", "titel": "Modell: Der Eiercode-Detektiv", "kurz": "Codes auf Eiern entschlüsseln", "inhalt": EIERCODE, "skripte": ["assets/reihe2.js"]},
]
Z.SYMBOLE["eiercode-modell"] = '<path class="s f-sand" d="M32 8 C 46 8, 54 30, 54 40 C 54 52, 44 58, 32 58 C 20 58, 10 52, 10 40 C 10 30, 18 8, 32 8 Z"/><path class="k-koralle" stroke-width="3" d="M18 38 H 46"/>'
