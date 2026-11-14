"""Reihe 1: Aufgaben, Übungen und Modellseiten."""
import json
import zeichnungen as Z
import zeichnungen1 as Z1

AUFGABEN = {
"01-biologie": [
 ("I", "Erkläre, woher das Wort Biologie kommt und was es bedeutet.", 2),
 ("I", "Nenne vier Teilgebiete der Biologie und gib an, womit sie sich beschäftigen.", 4),
 ("II", "Ordne die Fragen einem Teilgebiet zu: Warum fallen im Herbst die Blätter? Wie viele Junge bekommt eine Katze? Warum bekommt man Muskelkater?", 3),
 ("II", "Überlege dir zu jedem Teilgebiet eine eigene Frage, die dich interessiert.", 4),
 ("III", "Wähle einen Beruf, für den man Biologie braucht. Recherchiere, was man dort macht, und stelle den Beruf der Klasse vor.", 0),
],
"02-kennzeichen": [
 ("I", "Nenne die Kennzeichen des Lebendigen und gib zu jedem ein Beispiel.", 6),
 ("II", "Prüfe, ob ein Kristall, ein Roboter-Staubsauger und eine Sonnenblume Lebewesen sind. Lege dazu eine Tabelle an wie im Lerntext.", 6),
 ("II", "Erkläre, warum eine Kerzenflamme kein Lebewesen ist, obwohl sie sich bewegt.", 3),
 ("II", "Beschreibe, woran man bei einer Pflanze Bewegung und Reizbarkeit erkennen kann.", 3),
 ("III", "Tom sagt: „Ein Samenkorn ist tot, es bewegt sich ja nicht.“ Nimm Stellung und schlage einen Versuch vor, mit dem man zeigen kann, dass Tom sich irrt.", 4),
],
"03-forschen": [
 ("I", "Nenne die sechs Schritte des Erkenntniswegs in der richtigen Reihenfolge.", 3),
 ("I", "Nenne die Abschnitte eines Versuchsprotokolls.", 3),
 ("II", "Erkläre, warum man bei einem Versuch nur eine Bedingung verändern darf. Nutze das Beispiel mit der Kresse.", 4),
 ("II", "Führe den Kresseversuch selbst durch und schreibe ein vollständiges Versuchsprotokoll.", 0),
 ("II", "Plane einen Versuch zu der Frage: Brauchen Kressesamen Licht zum Keimen? Gib an, was in beiden Schalen gleich ist und was verschieden.", 5),
 ("III", "Mia stellt eine Schale ohne Wasser in den dunklen Keller und eine Schale mit Wasser ans helle Fenster. Beurteile ihren Versuch.", 4),
],
"04-lupe-und-zeichnung": [
 ("I", "Beschreibe, wie man eine Lupe richtig benutzt.", 3),
 ("I", "Nenne fünf Regeln für eine biologische Zeichnung.", 5),
 ("II", "Untersuche ein Blatt mit der Lupe und fertige eine biologische Zeichnung an.", 0),
 ("II", "Vergleiche die beiden Zeichnungen im Lerntext. Erkläre, was an der rechten Zeichnung falsch ist.", 4),
 ("II", "Erstelle einen Steckbrief zu einem Tier oder einer Pflanze aus deiner Umgebung.", 0),
],
"05-wirbeltiere-und-wirbellose": [
 ("I", "Erkläre den Unterschied zwischen Wirbeltieren und Wirbellosen.", 3),
 ("I", "Nenne die fünf Klassen der Wirbeltiere mit ihrer Körperbedeckung und je einem Beispiel.", 5),
 ("II", "Ordne zu: Wirbeltier oder Wirbelloses? Hund, Ameise, Forelle, Weinbergschnecke, Amsel, Regenwurm, Kreuzspinne, Blindschleiche.", 4),
 ("II", "Ordne die Tiere einer Wirbeltierklasse zu: Fledermaus, Pinguin, Hai, Kröte, Schildkröte. Begründe mit Merkmalen.", 5),
 ("III", "Ein Wal lebt im Meer wie ein Fisch. Recherchiere, zu welcher Klasse er gehört, und begründe.", 4),
],
"06-bestimmen": [
 ("I", "Beschreibe, wie ein Bestimmungsschlüssel aufgebaut ist.", 3),
 ("II", "Bestimme mit dem Bestimmungsschlüssel ein Tier mit 8 Beinen und eines ohne Beine mit vielen Ringen. Schreibe den Weg auf.", 4),
 ("II", "Sucht auf dem Schulgelände unter Steinen und im Laub nach Kleintieren. Bestimmt sie mit dem Schlüssel und notiert die Ergebnisse in einer Tabelle.", 0),
 ("II", "Erkläre, warum ein Bestimmungsschlüssel nach gut sichtbaren Merkmalen fragt und nicht nach der Farbe.", 3),
 ("III", "Erstelle mit deinem Partner einen eigenen Bestimmungsschlüssel für fünf Gegenstände aus deinem Mäppchen. Lasst eine andere Gruppe damit bestimmen.", 0),
],
}

UEBUNGEN = [
{
"slug": "r1-kennzeichen-zuordnen",
"titel": "Zuordnen: Kennzeichen des Lebendigen",
"kurz": "Beispiele dem passenden Kennzeichen zuordnen",
"typ": "zuordnen",
"anleitung": "Welches Kennzeichen des Lebendigen zeigt das Beispiel? Prüfen kannst du, wenn alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Ein Hund frisst und trinkt, später scheidet er Kot und Urin aus.", "rechts": "Stoffwechsel"},
 {"links": "Eine Katze springt auf das Sofa.", "rechts": "Bewegung"},
 {"links": "Aus einer Kaulquappe wird ein Frosch.", "rechts": "Wachstum und Entwicklung"},
 {"links": "Eine Amsel legt Eier und brütet Junge aus.", "rechts": "Fortpflanzung"},
 {"links": "Eine Schnecke zieht bei Berührung die Fühler ein.", "rechts": "Reizbarkeit"},
 {"links": "Unter dem Mikroskop sieht man winzige Bausteine in einem Blatt.", "rechts": "Aufbau aus Zellen"}
]}
},
{
"slug": "r1-forscherweg",
"titel": "Reihenfolge: Der Weg zur Erkenntnis",
"kurz": "Die Schritte beim Forschen ordnen",
"typ": "reihenfolge",
"anleitung": "Bringe Lenas Schritte beim Kresseversuch in die richtige Reihenfolge.",
"daten": {"schritte": [
 "Lena bemerkt, dass Kresse ohne Wasser nicht gekeimt ist.",
 "Sie fragt sich: Brauchen Kressesamen Wasser zum Keimen?",
 "Sie vermutet: Kressesamen keimen nur mit Wasser.",
 "Sie legt zwei gleiche Schalen an und gießt nur Schale A.",
 "Nach drei Tagen notiert sie: Nur in Schale A sind Keimlinge.",
 "Sie wertet aus: Ihre Vermutung stimmt."
]}
},
{
"slug": "r1-versuch-lueckentext",
"titel": "Lückentext: Das Versuchsprotokoll",
"kurz": "Fachbegriffe rund um den Versuch",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Am Anfang steht eine genaue [[Beobachtung]]. Daraus entsteht eine [[Frage]]. Eine begründete Vermutung heißt in der Wissenschaft [[Hypothese]]. Sie wird mit einem [[Versuch|Experiment]] überprüft. Dabei darf man nur eine [[Bedingung]] verändern.</p><p>Im Versuchsprotokoll steht unter [[Material]], was man braucht, und unter [[Durchführung]], was man Schritt für Schritt tut. Unter Beobachtung beschreibt man nur, was man sieht. Erst in der [[Auswertung]] erklärt man das Ergebnis.</p>"}
},
{
"slug": "r1-zeichnung-sortieren",
"titel": "Sortieren: Regeln für die biologische Zeichnung",
"kurz": "Was gehört in eine gute Zeichnung?",
"typ": "sortieren",
"anleitung": "Ist das richtig oder falsch bei einer biologischen Zeichnung? Ordne zu und prüfe.",
"daten": {"kategorien": ["richtig", "falsch"], "eintraege": [
 {"text": "mit gut gespitztem Bleistift zeichnen", "kategorie": "richtig"},
 {"text": "groß zeichnen, mindestens eine halbe Seite", "kategorie": "richtig"},
 {"text": "eine Überschrift und die Vergrößerung angeben", "kategorie": "richtig"},
 {"text": "mit dem Lineal gerade Beschriftungslinien nach rechts ziehen", "kategorie": "richtig"},
 {"text": "mit Buntstiften schön ausmalen", "kategorie": "falsch"},
 {"text": "Schatten und Schraffuren einzeichnen", "kategorie": "falsch"},
 {"text": "Dinge ergänzen, die man nicht gesehen hat", "kategorie": "falsch"},
 {"text": "Beschriftungslinien kreuz und quer ziehen", "kategorie": "falsch"}
]}
},
{
"slug": "r1-tiere-sortieren",
"titel": "Sortieren: Wirbeltier oder Wirbelloses?",
"kurz": "Tiere nach dem Skelett ordnen",
"typ": "sortieren",
"anleitung": "Hat das Tier eine Wirbelsäule? Ordne jedes Tier der richtigen Gruppe zu.",
"daten": {"kategorien": ["Wirbeltier", "Wirbelloses Tier"], "eintraege": [
 {"text": "Hund", "kategorie": "Wirbeltier"},
 {"text": "Forelle", "kategorie": "Wirbeltier"},
 {"text": "Amsel", "kategorie": "Wirbeltier"},
 {"text": "Grasfrosch", "kategorie": "Wirbeltier"},
 {"text": "Blindschleiche", "kategorie": "Wirbeltier"},
 {"text": "Ameise", "kategorie": "Wirbelloses Tier"},
 {"text": "Weinbergschnecke", "kategorie": "Wirbelloses Tier"},
 {"text": "Regenwurm", "kategorie": "Wirbelloses Tier"},
 {"text": "Kreuzspinne", "kategorie": "Wirbelloses Tier"},
 {"text": "Kellerassel", "kategorie": "Wirbelloses Tier"}
]}
},
{
"slug": "r1-quiz",
"titel": "Quiz: Biologie, die Lehre vom Leben",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Was bedeutet das Wort Biologie?", "optionen": ["Lehre vom Leben", "Lehre von den Steinen", "Lehre von den Sternen", "Lehre vom Wetter"], "richtig": 0, "erklaerung": "bios = Leben, logos = Lehre"},
 {"frage": "Womit beschäftigt sich die Botanik?", "optionen": ["mit Pflanzen", "mit Tieren", "mit dem Menschen", "mit Bakterien"], "richtig": 0, "erklaerung": "Die Zoologie beschäftigt sich mit Tieren."},
 {"frage": "Welches ist KEIN Kennzeichen des Lebendigen?", "optionen": ["Farbe", "Stoffwechsel", "Fortpflanzung", "Reizbarkeit"], "richtig": 0, "erklaerung": "Auch Steine und Autos haben eine Farbe."},
 {"frage": "Eine Schnecke zieht bei Berührung die Fühler ein. Welches Kennzeichen ist das?", "optionen": ["Reizbarkeit", "Wachstum", "Stoffwechsel", "Fortpflanzung"], "richtig": 0, "erklaerung": "Sie reagiert auf einen Reiz."},
 {"frage": "Warum ist eine Kerzenflamme kein Lebewesen?", "optionen": ["Sie zeigt nicht alle Kennzeichen des Lebendigen.", "Sie ist zu heiß.", "Sie bewegt sich nicht.", "Sie ist zu klein."], "richtig": 0, "erklaerung": "Sie wächst nicht, pflanzt sich nicht fort und reagiert nicht auf Reize."},
 {"frage": "Was ist eine Hypothese?", "optionen": ["eine begründete Vermutung", "ein Messgerät", "das Ergebnis eines Versuchs", "eine Zeichnung"], "richtig": 0, "erklaerung": "Sie wird mit einem Versuch überprüft."},
 {"frage": "Was gilt für einen guten Versuch?", "optionen": ["Man verändert nur eine Bedingung.", "Man verändert möglichst viele Bedingungen.", "Man macht ihn nur einmal und schreibt nichts auf.", "Man braucht keine Vermutung."], "richtig": 0, "erklaerung": "Sonst weiß man nicht, was das Ergebnis verursacht hat."},
 {"frage": "Was steht im Versuchsprotokoll unter Beobachtung?", "optionen": ["was man gesehen hat, ohne Erklärung", "die Erklärung des Ergebnisses", "die Materialliste", "die Frage"], "richtig": 0, "erklaerung": "Die Erklärung gehört in die Auswertung."},
 {"frage": "Wie benutzt man eine Lupe richtig?", "optionen": ["dicht ans Auge halten und den Gegenstand heranführen", "weit weg vom Auge halten", "damit in die Sonne schauen", "nur mit geschlossenem Auge"], "richtig": 0, "erklaerung": "Niemals mit der Lupe in die Sonne schauen!"},
 {"frage": "Womit fertigt man eine biologische Zeichnung an?", "optionen": ["mit Bleistift", "mit Wasserfarben", "mit Filzstiften", "mit Kugelschreiber und Buntstiften"], "richtig": 0, "erklaerung": "Ohne Farbe, Schatten und Schraffur."},
 {"frage": "Welches Tier ist ein Wirbeltier?", "optionen": ["Frosch", "Regenwurm", "Ameise", "Schnecke"], "richtig": 0, "erklaerung": "Frösche gehören zu den Amphibien."},
 {"frage": "Wie viele Beine hat eine Spinne?", "optionen": ["8", "6", "14", "4"], "richtig": 0, "erklaerung": "Insekten haben 6 Beine, Asseln 14."}
]}
},
]

TRAINING = [
{
"slug": "r1-fachbegriffe",
"titel": "Fachbegriffe: Biologie, die Lehre vom Leben",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Zoologie", "rechts": "Teilgebiet der Biologie, das Tiere erforscht"},
 {"links": "Botanik", "rechts": "Teilgebiet der Biologie, das Pflanzen erforscht"},
 {"links": "Stoffwechsel", "rechts": "Stoffe aufnehmen, verwerten und Reste ausscheiden"},
 {"links": "Reizbarkeit", "rechts": "Reize wahrnehmen und darauf reagieren"},
 {"links": "Hypothese", "rechts": "begründete Vermutung, die man überprüfen kann"},
 {"links": "Versuchsprotokoll", "rechts": "schriftliche Beschreibung eines Versuchs"},
 {"links": "Merkmal", "rechts": "Eigenschaft, die man beobachten oder messen kann"},
 {"links": "Wirbeltier", "rechts": "Tier mit Innenskelett und Wirbelsäule"},
 {"links": "Wirbelloses Tier", "rechts": "Tier ohne Wirbelsäule"},
 {"links": "Bestimmungsschlüssel", "rechts": "Ja-Nein-Fragen, mit denen man Lebewesen bestimmt"}
]}
},
{
"slug": "r1-bodentiere",
"titel": "Zuordnen: Bodentiere und ihre Merkmale",
"kurz": "Kleintiere an ihren Merkmalen erkennen",
"typ": "zuordnen",
"anleitung": "Welches Merkmal passt zu welchem Tier? Ordne zu und prüfe.",
"daten": {"paare": [
 {"links": "Ameise", "rechts": "6 Beine, Körper in drei Teile gegliedert"},
 {"links": "Spinne", "rechts": "8 Beine"},
 {"links": "Assel", "rechts": "14 Beine, flacher ovaler Körper, braucht Feuchtigkeit"},
 {"links": "Tausendfüßer", "rechts": "langer Körper mit sehr vielen Beinen"},
 {"links": "Regenwurm", "rechts": "keine Beine, Körper aus vielen Ringen"},
 {"links": "Weinbergschnecke", "rechts": "keine Beine, Gehäuse auf dem Rücken"}
]}
},
{
"slug": "r1-schreiben",
"titel": "Schreibtraining: Erklären in ganzen Sätzen",
"kurz": "Kennzeichen anwenden und einen Versuch planen",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Prüfe mithilfe der Kennzeichen des Lebendigen, ob ein Hund ein Lebewesen ist. Nenne zu jedem Kennzeichen ein Beispiel.",
  "hinweis": "Tipp: Gehe die Kennzeichen der Reihe nach durch und schreibe am Ende einen Schlusssatz.",
  "minWoerter": 40,
  "checkliste": ["Ich habe Bewegung mit einem Beispiel genannt.", "Ich habe Stoffwechsel mit einem Beispiel genannt.", "Ich habe Wachstum und Entwicklung genannt.", "Ich habe Fortpflanzung und Reizbarkeit genannt.", "Ich habe einen Schlusssatz geschrieben."],
  "muster": "Ein Hund kann sich aus eigener Kraft bewegen, zum Beispiel rennen und springen. Er frisst und trinkt und scheidet Kot und Urin aus, also hat er einen Stoffwechsel. Aus einem kleinen Welpen wird ein großer Hund, er wächst also und entwickelt sich. Hunde bekommen Junge, das ist Fortpflanzung. Wenn man den Hund ruft, dreht er den Kopf und kommt. Er reagiert also auf Reize. Außerdem besteht er wie alle Lebewesen aus Zellen. Weil alle Kennzeichen des Lebendigen zutreffen, ist der Hund ein Lebewesen."},
 {"frage": "Plane einen Versuch zu der Frage: Brauchen Kressesamen Licht zum Keimen? Beschreibe Vermutung, Material und Durchführung.",
  "hinweis": "Tipp: Denke daran, dass sich die beiden Schalen nur in einer Bedingung unterscheiden dürfen.",
  "minWoerter": 40,
  "checkliste": ["Ich habe eine Vermutung formuliert.", "Ich habe das Material aufgezählt.", "Ich habe beschrieben, dass beide Schalen gleich vorbereitet werden.", "Ich habe beschrieben, dass sich die Schalen nur im Licht unterscheiden.", "Ich habe gesagt, was ich beobachten will."],
  "muster": "Ich vermute, dass Kressesamen auch ohne Licht keimen, weil Samen in der dunklen Erde keimen. Als Material brauche ich zwei gleiche Schalen, Watte, 40 Kressesamen, Wasser und einen Karton. In beide Schalen lege ich gleich viel Watte und je 20 Samen. Beide Schalen gieße ich gleich oft mit gleich viel Wasser und stelle sie an denselben warmen Platz. Über Schale B stülpe ich einen Karton, damit sie im Dunkeln steht. Schale A bleibt im Hellen. Nach drei Tagen schaue ich nach, in welcher Schale die Samen gekeimt sind, und notiere die Zahl der Keimlinge."}
]}
},
]

# ---------------------------------------------------------------- Modelle
DINGE = [
 {"name": "Katze", "bild": "katze", "werte": [1, 1, 1, 1, 1], "lebt": True,
  "erkl": ["Sie läuft, springt und klettert.", "Sie frisst, trinkt, atmet und scheidet aus.", "Aus dem Kätzchen wird eine große Katze.", "Sie bekommt Junge.", "Sie hört Geräusche und reagiert darauf."]},
 {"name": "Sonnenblume", "bild": "sonnenblume", "werte": [1, 1, 1, 1, 1], "lebt": True,
  "erkl": ["Sie dreht Blätter und Blüte langsam zum Licht.", "Sie nimmt Wasser und Stoffe aus dem Boden auf und bildet Nährstoffe.", "Aus dem Samen wächst eine große Pflanze.", "Sie bildet viele Samen.", "Sie reagiert auf Licht."]},
 {"name": "Kerzenflamme", "bild": "kerze", "werte": [0, 0, -1, -1, -1], "lebt": False,
  "erkl": ["Sie flackert, aber nur durch Luftzug, nicht aus eigener Kraft. Beide Antworten sind vertretbar.", "Sie verbraucht Wachs und Luft und gibt Abgase ab. Das ähnelt einem Stoffwechsel, beide Antworten sind vertretbar.", "Sie wächst nicht wie ein Lebewesen.", "Man kann mit ihr eine andere Kerze anzünden, das ist aber keine Fortpflanzung.", "Sie nimmt keine Reize wahr."]},
 {"name": "Auto", "bild": "auto", "werte": [0, 0, -1, -1, 0], "lebt": False,
  "erkl": ["Es fährt nur mit Fahrer oder Programm. Beide Antworten sind vertretbar.", "Es verbraucht Benzin oder Strom. Das ähnelt einem Stoffwechsel, beide Antworten sind vertretbar.", "Ein Auto wächst nicht.", "Autos bekommen keine Nachkommen.", "Manche Autos haben Sensoren, die sind aber eingebaut. Beide Antworten sind vertretbar."]},
 {"name": "Kristall", "bild": "kristall", "werte": [-1, -1, 0, -1, -1], "lebt": False,
  "erkl": ["Ein Kristall bewegt sich nicht.", "Er nimmt keine Nahrung auf.", "In einer Salzlösung wird er größer, weil sich außen neue Teilchen anlagern. Das ist kein Wachstum wie bei Lebewesen, beide Antworten sind vertretbar.", "Er bekommt keine Nachkommen.", "Er reagiert nicht auf Reize."]},
 {"name": "Saugroboter", "bild": "roboter", "werte": [1, 0, -1, -1, 0], "lebt": False,
  "erkl": ["Er fährt selbstständig durch die Wohnung.", "Er lädt Strom an der Station. Das ähnelt einem Stoffwechsel, beide Antworten sind vertretbar.", "Er wächst nicht.", "Er baut keine neuen Roboter.", "Er weicht Hindernissen aus, weil er so programmiert ist. Beide Antworten sind vertretbar."]},
 {"name": "Fliegenpilz", "bild": "pilz", "werte": [0, 1, 1, 1, 1], "lebt": True,
  "erkl": ["Pilze bewegen sich kaum, ihr Geflecht wächst aber langsam durch den Boden. Beide Antworten sind vertretbar.", "Er nimmt Nährstoffe aus dem Boden auf.", "Er wächst aus dem Boden heraus.", "Er bildet Sporen, aus denen neue Pilze wachsen.", "Er wächst zum Beispiel immer nach oben, er reagiert also auf die Schwerkraft."]},
 {"name": "Regenwurm", "bild": "regenwurm", "werte": [1, 1, 1, 1, 1], "lebt": True,
  "erkl": ["Er kriecht durch die Erde.", "Er frisst Erde und Pflanzenreste und scheidet Krümel aus.", "Junge Würmer werden größer.", "Er legt Eier in kleinen Kokons.", "Er flieht vor Licht und reagiert auf Erschütterungen."]},
]
KENNZ = ["Bewegung", "Stoffwechsel", "Wachstum", "Fortpflanzung", "Reizbarkeit"]

_auto = ('<g transform="translate(0 10)"><path class="s f-blau" d="M-56 10 V -6 Q -54 -14 -44 -16 L -30 -36 Q -26 -40 -20 -40 H 22 Q 28 -40 32 -34 L 44 -16 Q 56 -14 58 -4 V 10 Z"/>'
         '<path class="s f-weiss" d="M-24 -34 H -2 V -18 H -36 Z M 4 -34 H 22 L 34 -18 H 4 Z"/><circle class="s f-papier" cx="-32" cy="12" r="12"/><circle class="s f-papier" cx="34" cy="12" r="12"/></g>')
_kristall = '<path class="s f-blau-weich" d="M0 -44 L 26 -14 L 18 36 L -18 36 L -26 -14 Z"/><path class="s2" fill="none" d="M0 -44 L 0 36 M -26 -14 L 26 -14"/>'
_roboter = ('<ellipse class="s f-papier" cx="0" cy="14" rx="52" ry="18"/><ellipse class="s f-weiss" cx="0" cy="4" rx="52" ry="18"/>'
            '<circle class="s f-blau" cx="0" cy="0" r="8"/><path class="s2" fill="none" d="M-30 -2 q 6 -6 12 0"/>')
_pilz = ('<path class="s f-weiss" d="M-10 -2 C -12 20, -12 34, -16 42 H 16 C 12 34, 12 20, 10 -2 Z"/>'
         '<path class="s f-rosa-tief" d="M-46 2 C -46 -36, 46 -36, 46 2 Z"/>' + "".join(f'<circle class="f-weiss" cx="{x}" cy="{y}" r="4"/>' for x, y in [(-26, -10), (-6, -20), (14, -12), (30, -4), (-36, -2)]))
_BILDER = {
    "katze": Z.katze(0, 0, 0.9), "sonnenblume": Z.sonnenblume(0, -26, 0.55), "kerze": Z.kerze(0, 0, 0.9),
    "auto": _auto, "kristall": _kristall, "roboter": _roboter, "pilz": _pilz, "regenwurm": Z.regenwurm(0, 0, 0.8),
}


def _karte(d, k):
    return (f'<button type="button" class="kc-ding" data-nr="{k}" aria-pressed="false">'
            f'{Z.deko("-60 -60 120 120", _BILDER[d["bild"]], "ill kc-bild")}<span>{d["name"]}</span></button>')


KENNZEICHEN_CHECK = f"""
<p class="lead">Ist das ein Lebewesen? Wähle einen Gegenstand oder ein Lebewesen aus und prüfe jedes Kennzeichen. Erst wenn du alle fünf beantwortet hast, kannst du auswerten.</p>
<div class="modell" id="kc">
  <div class="kc-auswahl" role="group" aria-label="Gegenstand oder Lebewesen wählen">{''.join(_karte(d, k) for k, d in enumerate(DINGE))}</div>
  <div class="kc-tabelle" hidden>
    <h3 id="kc-name"></h3>
    <div id="kc-zeilen"></div>
    <div class="knopfreihe"><button type="button" class="knopf" id="kc-pruefen" disabled>Auswerten</button></div>
    <div class="schritt-text" id="kc-ergebnis" aria-live="polite"></div>
  </div>
</div>
<script type="application/json" id="kc-daten">{json.dumps({"dinge": [{k: v for k, v in d.items() if k != "bild"} for d in DINGE], "kennzeichen": KENNZ}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Prüfe alle acht Beispiele. Notiere in einer Tabelle, welche Kennzeichen jeweils zutreffen.</li>
  <li>Bei manchen Kennzeichen sind beide Antworten vertretbar. Erkläre an einem Beispiel, warum.</li>
  <li>Finde selbst ein weiteres Beispiel für etwas, das lebendig wirkt, aber kein Lebewesen ist.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Das Kennzeichen „Aufbau aus Zellen“ ist hier weggelassen, weil man es ohne Mikroskop nicht prüfen kann. In der Wirklichkeit ist nicht jedes Kennzeichen immer zu sehen: Ein ruhendes Samenkorn zeigt erst beim Keimen, dass es lebt.</p>
"""


def _baum():
    return {k: list(v) for k, v in Z1.SCHLUESSEL.items()}


_TIERKARTEN = {name: Z.deko("-70 -60 140 120", f(0, 0, 0.95), "ill bs-tierbild") for name, (titel, f) in Z1.ERGEBNISSE.items()}

BESTIMMEN = f"""
<p class="lead">Ein Kleintier aus dem Laub sitzt in deiner Becherlupe. Beantworte die Fragen des Bestimmungsschlüssels. Schau dir das Tier dafür genau an!</p>
<div class="modell" id="bs">
  <div class="bs-flaeche">
    <figure class="bs-tier"><div id="bs-bild"></div><figcaption>Dein Fundtier</figcaption></figure>
    <div class="schritt-text">
      <p id="bs-weg" class="legende"></p>
      <h3 id="bs-frage"></h3>
      <div class="knopfreihe" id="bs-knoepfe">
        <button type="button" class="knopf" data-antwort="ja">Ja</button>
        <button type="button" class="knopf" data-antwort="nein">Nein</button>
      </div>
      <div id="bs-ergebnis" aria-live="polite"></div>
    </div>
  </div>
  <p class="legende" id="bs-stand"></p>
</div>
<div hidden id="bs-vorlagen">{''.join(f'<template data-tier="{n}">{svgc}</template>' for n, svgc in _TIERKARTEN.items())}</div>
<script type="application/json" id="bs-daten">{json.dumps({"baum": _baum(), "namen": {n: t for n, (t, _) in Z1.ERGEBNISSE.items()}}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Bestimme alle sieben Tiere. Schreibe für jedes Tier den Weg durch den Schlüssel auf.</li>
  <li>Erkläre, warum man beim Bestimmen immer mit der ersten Frage beginnt.</li>
  <li>Gehe auf dem Schulhof auf die Suche und bestimme echte Tiere mit dem Schlüssel aus dem Lerntext.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Dieser Schlüssel kennt nur sieben Tiergruppen. Echte Bestimmungsschlüssel haben viel mehr Fragen und führen oft bis zur genauen Art, zum Beispiel „Kellerassel“ oder „Rote Waldameise“. Die Zeichnungen sind vereinfacht.</p>
"""

# Szene für die Lupensuche: ein großes Blatt mit winzigen versteckten Tieren
_VERSTECKT = [
    ("marienkaefer", "Marienkäfer", 150, 120, lambda x, y: Z.marienkaefer(x, y, 0.1, 30)),
    ("ameise", "Ameise", 330, 220, lambda x, y: Z.ameise(x, y, 0.1, -40)),
    ("spinne", "Spinne", 470, 110, lambda x, y: Z.spinne(x, y, 0.09)),
    ("schnecke", "Schnecke", 240, 300, lambda x, y: Z.schnecke(x, y, 0.1)),
    ("blattlaus", "Blattlaus", 420, 290, lambda x, y: f'<g transform="translate({x} {y}) scale(0.1)"><ellipse class="s f-gruen" cx="0" cy="0" rx="34" ry="24"/><circle class="s f-gruen" cx="34" cy="0" r="12"/>' + "".join(f'<path class="s2" fill="none" d="M{bx} 18 l -6 16 M {bx} -18 l -6 -16"/>' for bx in (-14, 0, 14)) + '<path class="s2" fill="none" d="M44 -6 q 20 -20 30 -20 M 44 6 q 20 20 30 20"/></g>'),
]


def _szene():
    i = '<rect class="f-gruen-weich" x="0" y="0" width="600" height="400"/>'
    i += '<path class="s f-gruen" d="M40 200 C 120 40, 420 20, 560 190 C 420 380, 140 370, 40 200 Z"/>'
    i += '<path class="s2 k-gruen" fill="none" d="M20 200 H 560 M150 200 L 110 120 M 230 200 L 200 90 M 330 200 L 320 70 M 430 200 L 450 90 M 150 200 L 110 290 M 240 200 L 210 320 M 340 200 L 330 330 M 440 200 L 460 310"/>'
    i += "".join(f'<circle class="f-gelb-weich" cx="{x}" cy="{y}" r="2" opacity=".7"/>' for x, y in [(100, 160), (180, 240), (260, 140), (380, 260), (500, 210), (300, 300), (210, 110)])
    for key, name, x, y, f in _VERSTECKT:
        i += f'<g class="lp-tier" data-tier="{key}">{f(x, y)}</g>'
    return i


LUPE = f"""
<p class="lead">Auf diesem Blatt verstecken sich fünf winzige Tiere. Mit bloßem Auge sind sie kaum zu erkennen. Bewege die Lupe über das Blatt (mit der Maus oder dem Finger) und tippe auf die Tiere, die du entdeckst.</p>
<div class="modell" id="lp">
  <div class="lp-flaeche">
    <svg id="lp-bild" class="ill" viewBox="0 0 600 400" role="img" aria-label="Blatt mit versteckten Tieren und einer beweglichen Lupe" xmlns="http://www.w3.org/2000/svg">
      <defs><clipPath id="lp-clip"><circle id="lp-kreis" cx="300" cy="200" r="70"/></clipPath></defs>
      <g id="lp-normal">{_szene()}</g>
      <g clip-path="url(#lp-clip)"><g id="lp-gross">{_szene()}</g></g>
      <circle id="lp-rand" cx="300" cy="200" r="70" fill="none" style="stroke:var(--tinte)" stroke-width="6"/>
      <rect id="lp-griff" x="350" y="250" width="70" height="18" rx="9" class="s f-braun" transform="rotate(45 350 250)"/>
    </svg>
  </div>
  <div class="schritt-text" aria-live="polite"><p id="lp-text">Gefunden: 0 von 5</p><ul id="lp-liste" class="lp-liste">{''.join(f'<li data-tier="{k}">? ? ?</li>' for k, *_ in _VERSTECKT)}</ul></div>
  <div class="modell-steuerung"><label for="lp-v">Vergrößerung: <strong id="lp-v-t">3-fach</strong></label><input type="range" id="lp-v" min="2" max="6" step="1" value="3" class="breit-regler"></div>
</div>
<script type="application/json" id="lp-daten">{json.dumps({k: n for k, n, *_ in _VERSTECKT}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Finde alle fünf Tiere. Ab welcher Vergrößerung erkennst du sie gut?</li>
  <li>Ordne die gefundenen Tiere: Welche sind Insekten, welche nicht? Begründe.</li>
  <li>Untersuche draußen ein echtes Blatt mit der Lupe und fertige eine biologische Zeichnung an.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Eine echte Lupe zeigt nicht nur ein größeres Bild, sondern auch feine Einzelheiten wie Härchen, die man mit bloßem Auge gar nicht sieht. Am Bildschirm wird nur eine Zeichnung vergrößert. Die Tiere sind außerdem nicht maßstabsgetreu.</p>
"""

MODELLE = [
 {"slug": "kennzeichen-check", "titel": "Modell: Lebt das?", "kurz": "Die Kennzeichen des Lebendigen an acht Beispielen prüfen", "inhalt": KENNZEICHEN_CHECK, "skripte": ["assets/reihe1.js"]},
 {"slug": "bestimmen-modell", "titel": "Modell: Bodentiere bestimmen", "kurz": "Kleintiere mit dem Bestimmungsschlüssel bestimmen", "inhalt": BESTIMMEN, "skripte": ["assets/reihe1.js"]},
 {"slug": "lupen-suche", "titel": "Modell: Mit der Lupe auf Entdeckungstour", "kurz": "Winzige Tiere auf einem Blatt entdecken", "inhalt": LUPE, "skripte": ["assets/reihe1.js"]},
]
