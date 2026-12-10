"""Reihe 2: Infotexte zu Nutztieren (Grundlage für Präsentationen mit Vortrag).

Jeder Infotext hat zwei Fassungen, zwischen denen man auf der Seite umschaltet:
  ausfuehrlich – Fließtext mit Fachbegriffen
  einfach      – einfache Sprache in Stichpunkten (auch für Förderschwerpunkt Lernen)
"""
import zeichnungen as Z
from nutztier_symbole import SYMBOL_FKT


def _familie(t):
    m, w, j = t["familie"]
    return ('<div class="tabelle-scroll"><table class="familie"><thead><tr><th>Männchen</th><th>Weibchen</th><th>Jungtier</th></tr></thead>'
            f'<tbody><tr><td>{m}</td><td>{w}</td><td>{j}</td></tr></tbody></table></div>\n')


def _fassung_a(t):
    h = f'<p class="lead">{t["lead"]}</p>\n' + _familie(t)
    for titel, inhalt in t["abschnitte"]:
        h += f"<h2>{titel}</h2>\n{inhalt}\n"
    return h


def _fassung_e(t):
    h = f'<p class="lead">{t["lead_e"]}</p>\n' + _familie(t)
    for titel, punkte in t["einfach"]:
        h += f"<h2>{titel}</h2>\n<ul>\n" + "".join(f"  <li>{p}</li>\n" for p in punkte) + "</ul>\n"
    return h


T = []

# ====================================================================== Honigbiene
T.append({
"slug": "honigbiene", "titel": "Die Honigbiene",
"kurz": "Ein Insekt, das Honig liefert und Blüten bestäubt",
"familie": ("Drohne", "Königin und Arbeiterin", "Larve"),
"lead": "Die Honigbiene ist das kleinste Nutztier des Menschen. Sie liefert uns Honig und Wachs. Noch wichtiger ist aber ihre Arbeit als Bestäuberin von Blüten.",
"abschnitte": [
("Herkunft", "<p>Honigbienen sind keine Haustiere wie Kühe oder Hühner. Sie leben bis heute auch wild. Schon vor vielen tausend Jahren haben Menschen den Honig wilder Bienen gesammelt. Später haben sie den Bienen Behausungen gebaut. Heute halten <strong>Imkerinnen und Imker</strong> die Bienen in Holzkästen, den <strong>Bienenstöcken</strong> (Beuten).</p>"),
("Körperbau", "<p>Die Honigbiene ist ein <strong>Insekt</strong>. Ihr Körper besteht aus drei Teilen: Kopf, Brust und Hinterleib. Sie hat sechs Beine und vier Flügel. Der Körper ist behaart und gelb-schwarz oder braun gestreift. An den Hinterbeinen hat sie kleine „Körbchen“, in denen sie Blütenstaub (Pollen) transportiert. Die Arbeiterinnen haben am Hinterleib einen <strong>Stachel</strong>.</p>"),
("Das Bienenvolk", "<p>Honigbienen leben in einem großen <strong>Volk</strong> mit bis zu 50 000 Tieren. Jedes Tier hat eine Aufgabe:</p><ul><li><strong>Königin:</strong> Es gibt nur eine. Sie legt im Sommer bis zu 2000 Eier am Tag.</li><li><strong>Arbeiterinnen:</strong> Das sind fast alle Bienen im Volk. Sie putzen, füttern die Larven, bauen Waben aus Wachs, bewachen den Eingang und sammeln Nektar und Pollen.</li><li><strong>Drohnen:</strong> Das sind die Männchen. Sie haben keinen Stachel und begatten die Königin.</li></ul><p>Aus den Eiern schlüpfen Larven. Sie wachsen in den sechseckigen Zellen der <strong>Waben</strong> heran.</p>"),
("Ernährung und Honig", "<p>Die Arbeiterinnen saugen mit ihrem Rüssel <strong>Nektar</strong>, einen süßen Saft aus den Blüten. Im Bienenstock wird der Nektar weiterverarbeitet: Die Bienen geben Stoffe aus ihrem Körper dazu und lassen Wasser verdunsten. So entsteht <strong>Honig</strong>. Er ist der Wintervorrat des Volkes. Der Pollen ist das eiweißreiche Futter für die Larven.</p>"),
("Nutzen für den Menschen", "<p>Wir nutzen den <strong>Honig</strong> und das <strong>Bienenwachs</strong>, zum Beispiel für Kerzen und Cremes. Viel wichtiger ist die <strong>Bestäubung</strong>: Wenn eine Biene von Blüte zu Blüte fliegt, trägt sie Pollen mit. Nur bestäubte Blüten können Früchte bilden. Ohne Bienen gäbe es zum Beispiel viel weniger Äpfel, Kirschen und Erdbeeren.</p><p>Leider sind Bienen gefährdet: Es gibt weniger blühende Wiesen, und manche Pflanzenschutzmittel schaden ihnen.</p>"),
],
"lead_e": "Die Honigbiene ist ein kleines Insekt. Sie macht Honig.",
"einfach": [
("Wie sieht sie aus?", ["Sie hat <strong>3 Körperteile</strong>: Kopf, Brust und Hinterleib.", "Sie hat <strong>6 Beine</strong> und <strong>4 Flügel</strong>.", "Sie ist gelb-schwarz oder braun gestreift.", "Arbeiterinnen haben einen <strong>Stachel</strong>."]),
("Wo lebt sie?", ["Bienen leben in einem <strong>Volk</strong>. Das sind sehr viele Bienen.", "Ihr Zuhause ist der <strong>Bienenstock</strong>.", "Der Mensch, der Bienen hält, heißt <strong>Imker</strong> oder Imkerin."]),
("Wer macht was?", ["Die <strong>Königin</strong> legt Eier.", "Die <strong>Arbeiterinnen</strong> machen alle anderen Arbeiten.", "Die <strong>Drohnen</strong> sind die Männchen."]),
("Was frisst sie?", ["<strong>Nektar</strong>: ein süßer Saft aus Blüten", "<strong>Pollen</strong>: Blütenstaub"]),
("Was bekommen wir von ihr?", ["<strong>Honig</strong>", "<strong>Wachs</strong> für Kerzen", "Bienen <strong>bestäuben</strong> Blüten. Dann wachsen Äpfel, Kirschen und Erdbeeren."]),
],
"wusstest": "Bienen können tanzen! Mit dem <strong>Schwänzeltanz</strong> zeigt eine Biene den anderen, in welcher Richtung und wie weit entfernt sie Blüten gefunden hat.",
"merke": "Die Honigbiene ist ein Insekt und lebt in einem Volk mit Königin, Arbeiterinnen und Drohnen. Sie liefert Honig und Wachs. Am wichtigsten ist, dass sie Blüten bestäubt.",
"ideen": "Zeige ein Glas Honig und eine Bienenwachskerze. Zeige auf einem Bild, wie der Schwänzeltanz funktioniert.",
})

# ====================================================================== Kuh
T.append({
"slug": "kuh", "titel": "Das Rind (die Kuh)",
"kurz": "Ein Wiederkäuer, der Milch, Fleisch und Leder liefert",
"familie": ("Stier (Bulle)", "Kuh", "Kalb"),
"lead": "Das Rind ist eines der wichtigsten Nutztiere der Welt. Es liefert Milch, Fleisch und Leder. Das weibliche Rind nennt man Kuh.",
"abschnitte": [
("Herkunft", "<p>Alle Hausrinder stammen vom <strong>Auerochsen</strong> ab. Das war ein großes, wildes Rind mit langen Hörnern. Vor etwa 10 000 Jahren begannen Menschen, Auerochsen zu zähmen und zu züchten. Der Auerochse selbst ist inzwischen ausgestorben. Durch <strong>Züchtung</strong> sind viele Rassen entstanden: <strong>Milchrassen</strong> geben besonders viel Milch, <strong>Fleischrassen</strong> setzen viel Fleisch an. Die schwarz-weiß gefleckten Kühe sind eine typische Milchrasse.</p>"),
("Körperbau", "<p>Rinder haben einen großen, schweren Körper. Eine Milchkuh wiegt etwa 600 bis 700 Kilogramm. Rinder gehen auf zwei Zehen, die von Hufen geschützt sind. Man nennt sie deshalb <span class=\"fachwort\">Paarhufer</span>. Viele Rinder tragen <strong>Hörner</strong>. Am Euter der Kuh hängen vier Zitzen.</p>"),
("Ernährung: ein Wiederkäuer", "<p>Rinder sind <strong>Pflanzenfresser</strong>. Sie fressen Gras, Heu und Silage. Gras ist schwer zu verdauen. Deshalb haben Rinder einen Magen mit <strong>vier Abschnitten</strong>: Pansen, Netzmagen, Blättermagen und Labmagen. Zuerst schlucken sie das Gras fast unzerkaut in den Pansen. Später würgen sie es wieder hoch und kauen es in Ruhe ein zweites Mal. Man nennt das <span class=\"fachwort\">Wiederkäuen</span>. Eine Kuh trinkt am Tag bis zu 100 Liter Wasser.</p>"),
("Fortpflanzung", "<p>Nach etwa <strong>9 Monaten</strong> Tragzeit bringt die Kuh meistens ein <strong>Kalb</strong> zur Welt. Das Kalb kann schon kurz nach der Geburt stehen. Eine Kuh gibt nur Milch, nachdem sie ein Kalb bekommen hat. Deshalb bekommen Milchkühe regelmäßig Kälber.</p>"),
("Haltung und Nutzen", "<p>Rinder leben auf der <strong>Weide</strong> oder im <strong>Stall</strong>. Moderne Ställe sind oft Laufställe, in denen sich die Tiere frei bewegen können. Rinder sind <strong>Herdentiere</strong> und brauchen Kontakt zu anderen Rindern.</p><p>Eine Milchkuh gibt etwa 25 bis 30 Liter Milch am Tag. Aus der <strong>Milch</strong> werden Butter, Käse, Joghurt und Quark. Außerdem liefern Rinder <strong>Fleisch</strong> und <strong>Leder</strong>. Der Mist und die Gülle der Rinder werden als <strong>Dünger</strong> auf die Felder gebracht.</p>"),
],
"lead_e": "Das Rind ist ein großes Nutztier. Es gibt uns Milch.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist der <strong>Auerochse</strong>.", "Das war ein wildes Rind. Heute gibt es ihn nicht mehr."]),
("Wie sieht es aus?", ["Rinder sind groß und schwer.", "Viele haben <strong>Hörner</strong>.", "Sie haben <strong>Hufe</strong>.", "Die Kuh hat ein <strong>Euter</strong>. Dort ist die Milch drin."]),
("Was frisst es?", ["Gras und Heu", "Rinder sind <strong>Wiederkäuer</strong>: Sie kauen ihr Futter zweimal.", "Ihr Magen hat <strong>4 Teile</strong>."]),
("Junge Tiere", ["Die Kuh ist 9 Monate trächtig.", "Dann kommt ein <strong>Kalb</strong> zur Welt."]),
("Wo lebt es?", ["auf der <strong>Weide</strong> oder im <strong>Stall</strong>", "Rinder leben in einer <strong>Herde</strong>."]),
("Was bekommen wir von ihm?", ["<strong>Milch</strong>: daraus macht man Käse, Butter und Joghurt", "<strong>Fleisch</strong>", "<strong>Leder</strong> für Schuhe und Taschen", "Mist als <strong>Dünger</strong>"]),
],
"wusstest": "Eine Kuh verbringt jeden Tag viele Stunden mit Wiederkäuen. Dabei kaut sie ihr Futter zehntausende Male.",
"merke": "Das Rind stammt vom Auerochsen ab. Es ist ein Pflanzenfresser und Wiederkäuer mit vier Magenabschnitten. Es liefert Milch, Fleisch und Leder.",
"ideen": "Bringe verschiedene Milchprodukte mit oder zeige Bilder davon. Erkläre den Weg des Futters durch die vier Magenabschnitte mit einer Zeichnung.",
})

# ====================================================================== Schwein
T.append({
"slug": "schwein", "titel": "Das Schwein",
"kurz": "Ein kluger Allesfresser mit feiner Nase",
"familie": ("Eber", "Sau", "Ferkel"),
"lead": "Schweine sind kluge und neugierige Tiere. In Deutschland werden sehr viele Schweine gehalten, vor allem für ihr Fleisch.",
"abschnitte": [
("Herkunft", "<p>Das Hausschwein stammt vom <strong>Wildschwein</strong> ab, das bis heute in unseren Wäldern lebt. Vor etwa 9000 Jahren begannen Menschen, Wildschweine zu halten. Durch <strong>Züchtung</strong> wurden die Tiere größer, schneller schwer und verloren ihr dichtes, dunkles Fell.</p>"),
("Körperbau", "<p>Schweine haben einen kräftigen Körper und kurze Beine. Ihre Haut ist mit <strong>Borsten</strong> bedeckt. Sehr typisch ist der <strong>Rüssel</strong> mit der flachen Rüsselscheibe. Damit wühlen Schweine im Boden. Schweine können sehr gut <strong>riechen</strong>. Sie sind <span class=\"fachwort\">Paarhufer</span> wie Rinder.</p>"),
("Ernährung", "<p>Schweine sind <strong>Allesfresser</strong>. Sie fressen Wurzeln, Körner, Kartoffeln, Obst, Würmer und kleine Tiere. Im Stall bekommen sie meist Futter aus Getreide, Mais und Soja. Ihr Gebiss hat Schneidezähne, Eckzähne und Backenzähne, es ist ein <span class=\"fachwort\">Allesfressergebiss</span>.</p>"),
("Fortpflanzung", "<p>Die Tragzeit dauert <strong>3 Monate, 3 Wochen und 3 Tage</strong>. Dann bringt die Sau oft 10 bis 14 <strong>Ferkel</strong> zur Welt. Die Ferkel trinken mehrere Wochen lang Milch an den Zitzen der Mutter.</p>"),
("Verhalten und Haltung", "<p>Schweine leben gerne in Gruppen. Sie sind sehr <strong>sauber</strong>: Wenn sie genug Platz haben, trennen sie Schlafplatz und Toilettenplatz. Schweine können kaum schwitzen. Um sich abzukühlen, wälzen sie sich im Schlamm. Man nennt das <strong>Suhlen</strong>. Die Schlammschicht schützt außerdem vor Sonnenbrand und Insekten.</p><p>Die meisten Schweine leben in großen Ställen. Dort haben sie oft wenig Platz und keinen Auslauf. In der artgerechten Haltung haben Schweine Stroh zum Wühlen, Auslauf ins Freie und mehr Platz.</p>"),
("Nutzen für den Menschen", "<p>Schweine liefern vor allem <strong>Fleisch</strong>. Daraus werden Schnitzel, Schinken und viele Wurstsorten gemacht. Außerdem werden <strong>Leder</strong>, <strong>Fett</strong> (Schmalz) und <strong>Borsten</strong> für Pinsel und Bürsten genutzt.</p>"),
],
"lead_e": "Das Schwein ist ein kluges Nutztier. Es kann sehr gut riechen.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist das <strong>Wildschwein</strong>.", "Wildschweine leben bei uns im Wald."]),
("Wie sieht es aus?", ["Schweine haben kurze Beine.", "Sie haben einen <strong>Rüssel</strong>.", "Die Haut hat <strong>Borsten</strong>."]),
("Was frisst es?", ["Schweine sind <strong>Allesfresser</strong>.", "Sie fressen Pflanzen und kleine Tiere.", "Mit dem Rüssel wühlen sie in der Erde."]),
("Junge Tiere", ["Die Sau ist 3 Monate, 3 Wochen und 3 Tage trächtig.", "Sie bekommt viele <strong>Ferkel</strong> auf einmal."]),
("Wo lebt es?", ["meistens im <strong>Stall</strong>, manchmal auf der Weide", "Schweine leben gern in einer Gruppe.", "Schweine sind sauber. Sie schlafen nicht dort, wo ihr Klo ist."]),
("Was bekommen wir von ihm?", ["<strong>Fleisch</strong> und Wurst", "<strong>Leder</strong>", "<strong>Borsten</strong> für Pinsel"]),
],
"wusstest": "Schweine schwitzen fast gar nicht. Wenn ihnen heiß ist, suhlen sie sich im Schlamm. Das kühlt und ist wie Sonnencreme für ihre Haut.",
"merke": "Das Hausschwein stammt vom Wildschwein ab. Es ist ein kluger Allesfresser mit einem sehr guten Geruchssinn. Es liefert vor allem Fleisch.",
"ideen": "Vergleiche ein Bild vom Wildschwein mit einem Hausschwein. Zeige, welche Produkte vom Schwein stammen.",
})

# ====================================================================== Ziege
T.append({
"slug": "ziege", "titel": "Die Ziege",
"kurz": "Eine geschickte Kletterin, die Milch und Käse liefert",
"familie": ("Ziegenbock", "Ziege (Geiß)", "Zicklein (Kitz)"),
"lead": "Ziegen sind neugierig, klug und sehr gute Kletterer. Sie gehören zu den ältesten Haustieren des Menschen.",
"abschnitte": [
("Herkunft", "<p>Die Hausziege stammt von der <strong>Bezoarziege</strong> ab. Sie lebt bis heute in den Bergen Vorderasiens. Schon vor etwa 10 000 Jahren hielten Menschen dort die ersten Ziegen. Heute gibt es viele Rassen für Milch, Fleisch oder Haare.</p>"),
("Körperbau", "<p>Ziegen haben ein kurzes oder langes Fell. Viele tragen <strong>Hörner</strong>, die nach hinten gebogen sind. Die Böcke haben oft einen Bart. Ziegen sind <span class=\"fachwort\">Paarhufer</span>. Ihre Hufe haben einen harten Rand und eine weiche Sohle. Damit finden sie auch auf steilen Felsen Halt. Auffällig sind die Augen: Die Pupillen sind <strong>waagerecht und rechteckig</strong>. So haben Ziegen einen sehr weiten Rundumblick.</p>"),
("Ernährung", "<p>Ziegen sind <strong>Pflanzenfresser</strong> und <strong>Wiederkäuer</strong> mit vier Magenabschnitten, genau wie Rinder. Sie fressen gerne Blätter, Zweige, Knospen, Kräuter und Rinde, aber auch Gras und Heu. Anders als oft behauptet, fressen Ziegen nicht alles. Sie sind beim Futter sogar ziemlich wählerisch.</p>"),
("Fortpflanzung", "<p>Nach etwa <strong>5 Monaten</strong> Tragzeit bekommt die Ziege ein bis drei <strong>Zicklein</strong>. Die Jungen können schon nach kurzer Zeit laufen und springen.</p>"),
("Haltung und Nutzen", "<p>Ziegen leben auf <strong>Weiden</strong> und im <strong>Stall</strong>. Sie brauchen Klettermöglichkeiten und einen trockenen Unterstand, denn sie mögen keinen Regen. Ziegen sind Herdentiere und dürfen nie allein gehalten werden.</p><p>Ziegen liefern <strong>Milch</strong>, aus der vor allem <strong>Ziegenkäse</strong> gemacht wird, und <strong>Fleisch</strong>. Aus den Haaren bestimmter Ziegenrassen gewinnt man sehr feine Wolle, zum Beispiel <strong>Kaschmir</strong>. Außerdem werden Ziegen in der <strong>Landschaftspflege</strong> eingesetzt: Sie fressen Büsche ab und verhindern, dass Wiesen zuwachsen.</p>"),
],
"lead_e": "Die Ziege ist ein neugieriges Nutztier. Sie kann sehr gut klettern.",
"einfach": [
("Woher kommt sie?", ["Der Vorfahre ist die <strong>Bezoarziege</strong>.", "Sie lebt in den Bergen."]),
("Wie sieht sie aus?", ["Viele Ziegen haben <strong>Hörner</strong>.", "Ziegenböcke haben oft einen <strong>Bart</strong>.", "Sie haben <strong>Hufe</strong>.", "Ihre Pupillen sind <strong>eckig</strong>."]),
("Was frisst sie?", ["Blätter, Zweige, Kräuter und Gras", "Ziegen sind <strong>Wiederkäuer</strong> wie Kühe."]),
("Junge Tiere", ["Die Ziege ist 5 Monate trächtig.", "Sie bekommt 1 bis 3 <strong>Zicklein</strong>."]),
("Wo lebt sie?", ["auf der Weide und im Stall", "Ziegen brauchen etwas zum <strong>Klettern</strong>.", "Ziegen dürfen nie allein leben."]),
("Was bekommen wir von ihr?", ["<strong>Milch</strong> und <strong>Ziegenkäse</strong>", "<strong>Fleisch</strong>", "weiche <strong>Wolle</strong> (Kaschmir)", "Ziegen fressen Büsche ab. So bleiben Wiesen frei."]),
],
"wusstest": "Ziegen haben eckige Pupillen. Damit sehen sie fast rundherum, ohne den Kopf zu drehen. So erkennen sie Feinde sehr früh.",
"merke": "Die Hausziege stammt von der Bezoarziege ab. Sie ist ein Wiederkäuer und eine sehr gute Kletterin. Sie liefert Milch, Käse, Fleisch und feine Wolle.",
"ideen": "Zeige ein Foto von Ziegen, die auf Felsen klettern. Bringe ein Stück Ziegenkäse oder ein Bild davon mit.",
})

# ====================================================================== Schaf
T.append({
"slug": "schaf", "titel": "Das Schaf",
"kurz": "Ein Herdentier, das Wolle liefert und Wiesen pflegt",
"familie": ("Schafbock (Widder)", "Mutterschaf (Aue)", "Lamm"),
"lead": "Schafe sind friedliche Herdentiere. Sie liefern Wolle, Fleisch und Milch und helfen bei der Pflege von Wiesen und Deichen.",
"abschnitte": [
("Herkunft", "<p>Das Hausschaf stammt von <strong>Wildschafen</strong> ab, zum Beispiel vom <strong>Mufflon</strong>. Wildschafe haben kein Wollkleid, sondern ein kurzes Fell. Erst durch <strong>Züchtung</strong> entstanden Schafe mit dichter Wolle, die immer weiter wächst.</p>"),
("Körperbau", "<p>Schafe haben einen stämmigen Körper. Bei den meisten Rassen ist er von dicker <strong>Wolle</strong> bedeckt. Die Wolle enthält ein Fett, das <strong>Wollfett</strong> (Lanolin). Es macht sie wasserabweisend. Viele Schafböcke tragen gedrehte <strong>Hörner</strong>. Schafe sind <span class=\"fachwort\">Paarhufer</span>.</p>"),
("Ernährung", "<p>Schafe sind <strong>Pflanzenfresser</strong> und <strong>Wiederkäuer</strong> mit vier Magenabschnitten. Sie fressen vor allem Gras, Kräuter und Heu. Dabei beißen sie das Gras sehr kurz ab. Darum nennt man sie auch „Rasenmäher auf vier Beinen“.</p>"),
("Fortpflanzung", "<p>Nach etwa <strong>5 Monaten</strong> Tragzeit bekommt das Mutterschaf ein oder zwei <strong>Lämmer</strong>, meistens im Frühling. Lämmer können schon kurz nach der Geburt laufen. Mutter und Lamm erkennen sich an der Stimme.</p>"),
("Haltung", "<p>Schafe sind <strong>Herdentiere</strong>. Allein bekommen sie Angst. Oft ziehen große Herden mit einem <strong>Schäfer</strong> oder einer Schäferin und Hütehunden über das Land. Schafe sind robust und können das ganze Jahr draußen leben.</p><p>An der Nordsee und an Flüssen grasen Schafe auf den <strong>Deichen</strong>. Mit ihren Hufen treten sie den Boden fest und halten das Gras kurz. So wird der Deich stabiler.</p>"),
("Nutzen für den Menschen", "<p>Die <strong>Wolle</strong> wächst ständig nach. Deshalb müssen Schafe ein- bis zweimal im Jahr <strong>geschoren</strong> werden. Das tut ihnen nicht weh. Aus der Wolle entstehen Pullover, Socken, Decken und Teppiche. Das Wollfett wird für Cremes verwendet. Schafe liefern außerdem <strong>Fleisch</strong> und <strong>Milch</strong>, aus der Schafskäse gemacht wird.</p>"),
],
"lead_e": "Das Schaf ist ein Nutztier mit dicker Wolle.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist ein <strong>Wildschaf</strong>, zum Beispiel das Mufflon.", "Wildschafe haben keine dicke Wolle."]),
("Wie sieht es aus?", ["Schafe haben dicke <strong>Wolle</strong>.", "Viele Böcke haben gedrehte <strong>Hörner</strong>.", "Sie haben <strong>Hufe</strong>."]),
("Was frisst es?", ["Gras, Kräuter und Heu", "Schafe sind <strong>Wiederkäuer</strong>."]),
("Junge Tiere", ["Das Schaf ist 5 Monate trächtig.", "Es bekommt 1 oder 2 <strong>Lämmer</strong>."]),
("Wo lebt es?", ["auf der <strong>Weide</strong>, oft das ganze Jahr", "Schafe leben in einer <strong>Herde</strong>.", "Ein <strong>Schäfer</strong> und Hunde passen auf die Herde auf."]),
("Was bekommen wir von ihm?", ["<strong>Wolle</strong> für Pullover und Socken", "<strong>Fleisch</strong>", "<strong>Milch</strong> und Schafskäse", "Schafe halten das Gras auf Wiesen und Deichen kurz."]),
],
"wusstest": "Ein Schaf liefert bei einer Schur mehrere Kilogramm Wolle. Wird ein Schaf nicht geschoren, wächst die Wolle immer weiter. Das wird für das Tier schwer und gefährlich.",
"merke": "Das Hausschaf stammt vom Wildschaf ab. Es ist ein Wiederkäuer und lebt in Herden. Es liefert Wolle, Fleisch und Milch und hält Wiesen und Deiche kurz.",
"ideen": "Bringe ein Stück Schafwolle oder einen Wollpullover mit. Zeige, wie Wolle zu Garn wird.",
})

# ====================================================================== Huhn
T.append({
"slug": "huhn", "titel": "Das Huhn",
"kurz": "Ein Vogel, der fast jeden Tag ein Ei legt",
"familie": ("Hahn", "Henne", "Küken"),
"lead": "Das Huhn ist das häufigste Nutztier der Welt. Es liefert uns Eier und Fleisch.",
"abschnitte": [
("Herkunft", "<p>Alle Haushühner stammen vom <strong>Bankivahuhn</strong> ab. Es lebt in den Wäldern Südostasiens. Ein wildes Bankivahuhn legt nur wenige Eier im Jahr. Durch <strong>Züchtung</strong> entstanden <strong>Legehennen</strong>, die bis zu 300 Eier im Jahr legen, und <strong>Masthühner</strong>, die sehr schnell wachsen.</p>"),
("Körperbau", "<p>Hühner sind <strong>Vögel</strong>. Sie haben Federn, einen Schnabel und zwei Beine mit Krallen. Fliegen können sie nur kurze Strecken. Auf dem Kopf tragen sie einen roten <strong>Kamm</strong>, unter dem Schnabel hängen die Kehllappen. Der Hahn ist größer und bunter als die Henne und hat lange, gebogene Schwanzfedern.</p>"),
("Ernährung", "<p>Hühner sind <strong>Allesfresser</strong>. Sie fressen Körner, Samen, Gras, Würmer und Insekten. Dazu <strong>scharren</strong> sie mit den Füßen im Boden und picken das Futter auf. Hühner haben keine Zähne. Sie schlucken kleine Steinchen, die im <strong>Muskelmagen</strong> das Futter zerreiben.</p>"),
("Fortpflanzung", "<p>Eine Henne legt Eier, auch ohne Hahn. Aus diesen Eiern können aber keine Küken schlüpfen. Nur wenn ein Hahn die Henne begattet hat, entwickelt sich im Ei ein Küken. Die Henne <strong>brütet</strong> die Eier aus, indem sie sie warm hält. Nach <strong>21 Tagen</strong> schlüpfen die <strong>Küken</strong>. Sie haben ein flauschiges Daunenkleid und können sofort laufen und picken.</p>"),
("Haltung", "<p>Hühner brauchen einen Stall mit Sitzstangen zum Schlafen und Nestern zum Eierlegen. Sie scharren gern, nehmen <strong>Sandbäder</strong> und brauchen Auslauf. Auf jedem Ei steht ein Code. Die erste Zahl zeigt die Haltungsform:</p><div class=\"tabelle-scroll\"><table><thead><tr><th>Zahl</th><th>Haltungsform</th></tr></thead><tbody><tr><td>0</td><td>ökologische Haltung (Bio), mit Auslauf</td></tr><tr><td>1</td><td>Freilandhaltung, mit Auslauf</td></tr><tr><td>2</td><td>Bodenhaltung im Stall, ohne Auslauf</td></tr><tr><td>3</td><td>Käfighaltung (Kleingruppe)</td></tr></tbody></table></div>"),
("Nutzen für den Menschen", "<p>Hühner liefern <strong>Eier</strong> und <strong>Fleisch</strong>. Eier enthalten viel Eiweiß und stecken in vielen Lebensmitteln, zum Beispiel in Nudeln und Kuchen. Die Federn werden zum Beispiel als Füllung für Kissen genutzt.</p>"),
],
"lead_e": "Das Huhn ist ein Vogel. Es legt Eier.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist das <strong>Bankivahuhn</strong>.", "Es lebt im Wald in Asien."]),
("Wie sieht es aus?", ["Hühner haben <strong>Federn</strong> und einen <strong>Schnabel</strong>.", "Auf dem Kopf haben sie einen roten <strong>Kamm</strong>.", "Der <strong>Hahn</strong> ist größer und bunter als die <strong>Henne</strong>."]),
("Was frisst es?", ["Körner, Gras, Würmer und Insekten", "Hühner <strong>scharren</strong> mit den Füßen.", "Hühner haben keine Zähne."]),
("Junge Tiere", ["Die Henne <strong>brütet</strong> die Eier aus.", "Nach <strong>21 Tagen</strong> schlüpfen die <strong>Küken</strong>."]),
("Wo lebt es?", ["im <strong>Hühnerstall</strong>, oft mit Auslauf", "Hühner brauchen Platz zum Scharren.", "Auf dem Ei steht, wie das Huhn lebt."]),
("Was bekommen wir von ihm?", ["<strong>Eier</strong>", "<strong>Fleisch</strong>", "<strong>Federn</strong> für Kissen"]),
],
"wusstest": "Eine Legehenne kann bis zu 300 Eier im Jahr legen. Das wilde Bankivahuhn legt nur etwa 10 bis 20.",
"merke": "Das Haushuhn stammt vom Bankivahuhn ab. Es ist ein Vogel und ein Allesfresser. Nach 21 Tagen Brutzeit schlüpfen die Küken. Hühner liefern Eier und Fleisch.",
"ideen": "Bringe einen Eierkarton mit und erkläre den Code auf dem Ei. Zeige die Entwicklung vom Ei zum Küken in Bildern.",
})

# ====================================================================== Esel
T.append({
"slug": "esel", "titel": "Der Esel",
"kurz": "Ein ausdauerndes Lasttier mit langen Ohren",
"familie": ("Hengst", "Stute", "Fohlen"),
"lead": "Esel sind kräftig, ausdauernd und klug. In vielen Ländern tragen sie bis heute schwere Lasten.",
"abschnitte": [
("Herkunft", "<p>Der Hausesel stammt vom <strong>Afrikanischen Wildesel</strong> ab. Er lebt in trockenen, steinigen Gebieten im Nordosten Afrikas. Vor etwa 6000 Jahren begannen Menschen dort, Esel als Lasttiere zu nutzen. Esel sind mit dem Pferd verwandt. Sie gehören zu den <span class=\"fachwort\">Pferdeartigen</span>.</p>"),
("Körperbau", "<p>Esel sind kleiner als Pferde und haben einen kräftigen Körper. Sehr auffällig sind die <strong>langen Ohren</strong>. Damit hören Esel sehr gut und können über die Ohren Wärme abgeben. Das Fell ist meist grau oder braun, das Maul ist oft hell. Esel haben an jedem Bein nur einen <strong>Huf</strong>. Ihre Hufe sind sehr hart und eignen sich für steinigen Boden.</p>"),
("Ernährung", "<p>Esel sind <strong>Pflanzenfresser</strong>. Sie fressen Gras, Heu, Stroh und Sträucher. Sie kommen mit wenig und hartem Futter aus, weil ihre Vorfahren in kargen Gebieten lebten. Zu viel saftiges Gras macht Esel sogar krank. Esel sind keine Wiederkäuer.</p>"),
("Fortpflanzung", "<p>Esel haben eine lange Tragzeit von etwa <strong>12 Monaten</strong>. Dann wird meist ein <strong>Fohlen</strong> geboren. Es kann schon nach kurzer Zeit stehen und laufen.</p>"),
("Verhalten und Haltung", "<p>Esel gelten als stur. In Wirklichkeit sind sie sehr <strong>vorsichtig</strong>: Bei Gefahr rennen sie nicht einfach weg wie Pferde, sondern bleiben stehen und prüfen die Lage. Esel sind gesellig und brauchen mindestens einen zweiten Esel. Ihr Fell ist nicht wasserdicht. Darum brauchen sie einen <strong>Unterstand</strong> gegen Regen.</p>"),
("Nutzen für den Menschen", "<p>Esel werden als <strong>Last- und Arbeitstiere</strong> genutzt, zum Beispiel zum Tragen von Gepäck in den Bergen oder zum Ziehen von Karren. Bei uns sind sie oft Begleiter bei Wanderungen oder leben auf Bauernhöfen und in Tierparks. Aus Eselsmilch werden Seifen und Cremes hergestellt.</p>"),
],
"lead_e": "Der Esel ist ein starkes Nutztier. Er hat lange Ohren.",
"einfach": [
("Woher kommt er?", ["Der Vorfahre ist der <strong>Afrikanische Wildesel</strong>.", "Der Esel ist mit dem <strong>Pferd</strong> verwandt."]),
("Wie sieht er aus?", ["Er hat sehr <strong>lange Ohren</strong>.", "Das Fell ist meist grau oder braun.", "Er hat an jedem Bein einen <strong>Huf</strong>."]),
("Was frisst er?", ["Gras, Heu, Stroh und Sträucher", "Esel brauchen nur wenig Futter."]),
("Junge Tiere", ["Die Eselstute ist <strong>12 Monate</strong> trächtig.", "Dann kommt ein <strong>Fohlen</strong> zur Welt."]),
("Wo lebt er?", ["auf der Weide mit einem <strong>Unterstand</strong>", "Esel brauchen Schutz vor Regen.", "Esel dürfen nicht allein leben."]),
("Was bekommen wir von ihm?", ["Esel <strong>tragen Lasten</strong>.", "Sie ziehen Karren.", "Esel begleiten Menschen beim Wandern."]),
],
"wusstest": "Esel sind nicht stur, sondern vorsichtig. Wenn ihnen etwas gefährlich vorkommt, bleiben sie lieber stehen und denken nach.",
"merke": "Der Hausesel stammt vom Afrikanischen Wildesel ab und ist mit dem Pferd verwandt. Er ist ein genügsamer Pflanzenfresser und wird als Last- und Arbeitstier genutzt.",
"ideen": "Vergleiche Esel und Pferd in einer Tabelle. Spiele den Ruf eines Esels vor (I-Aah) und lass die Klasse raten.",
})

# ====================================================================== Gans
T.append({
"slug": "gans", "titel": "Die Gans",
"kurz": "Ein wachsamer Wasservogel, der Fleisch und Federn liefert",
"familie": ("Ganter (Gänserich)", "Gans", "Gössel (Gänseküken)"),
"lead": "Gänse sind große, gesellige Vögel. Sie sind sehr wachsam und schnattern laut, wenn sich etwas Fremdes nähert.",
"abschnitte": [
("Herkunft", "<p>Die Hausgans stammt von der <strong>Graugans</strong> ab. Graugänse leben bis heute wild an Seen und Flüssen in Europa und Asien. Hausgänse sind meist größer und schwerer als Graugänse. Viele haben ein weißes Gefieder.</p>"),
("Körperbau", "<p>Gänse sind <strong>Wasservögel</strong> und gehören zu den <span class=\"fachwort\">Entenvögeln</span>. Sie haben einen langen Hals, einen kräftigen orangefarbenen Schnabel und Füße mit <strong>Schwimmhäuten</strong>. Unter den Deckfedern tragen sie weiche <strong>Daunen</strong>. Sie halten warm.</p>"),
("Ernährung", "<p>Gänse sind fast reine <strong>Pflanzenfresser</strong>. Sie rupfen mit dem Schnabel Gras und Kräuter ab und fressen Körner und Wasserpflanzen. Eine Gans braucht deshalb eine große Wiese zum Grasen.</p>"),
("Fortpflanzung", "<p>Gänse leben oft ein Leben lang mit demselben Partner zusammen. Die Gans legt mehrere Eier und brütet sie etwa <strong>28 bis 30 Tage</strong> lang aus. Der Ganter bewacht das Nest. Die Küken heißen <strong>Gössel</strong>. Sie können gleich nach dem Schlüpfen laufen und schwimmen.</p>"),
("Haltung", "<p>Gänse brauchen eine große <strong>Weide</strong>, eine Wasserstelle zum Baden und einen Stall für die Nacht. Sie leben in Gruppen. Weil Gänse bei Fremden laut schnattern, wurden sie früher als „Wachhunde“ auf Bauernhöfen gehalten.</p>"),
("Nutzen für den Menschen", "<p>Gänse liefern <strong>Fleisch</strong>, zum Beispiel die Martinsgans oder die Weihnachtsgans, und <strong>Eier</strong>. Ihre <strong>Federn</strong> und <strong>Daunen</strong> sind eine sehr warme Füllung für Bettdecken, Kissen und Jacken.</p>"),
],
"lead_e": "Die Gans ist ein großer Vogel. Sie passt gut auf.",
"einfach": [
("Woher kommt sie?", ["Der Vorfahre ist die <strong>Graugans</strong>.", "Graugänse leben wild an Seen."]),
("Wie sieht sie aus?", ["Gänse haben einen <strong>langen Hals</strong>.", "Der Schnabel ist orange.", "Sie haben <strong>Schwimmhäute</strong> an den Füßen.", "Unter den Federn haben sie weiche <strong>Daunen</strong>."]),
("Was frisst sie?", ["Gras, Kräuter und Körner"]),
("Junge Tiere", ["Die Gans brütet die Eier etwa 4 Wochen aus.", "Die Küken heißen <strong>Gössel</strong>.", "Sie können gleich laufen und schwimmen."]),
("Wo lebt sie?", ["auf einer großen <strong>Wiese</strong> mit Wasser", "nachts im Stall", "Gänse leben in einer Gruppe."]),
("Was bekommen wir von ihr?", ["<strong>Fleisch</strong>", "<strong>Federn</strong> und <strong>Daunen</strong> für Bettdecken", "Gänse <strong>passen auf</strong>: Sie schnattern laut bei Fremden."]),
],
"wusstest": "Vor über 2000 Jahren sollen Gänse die Stadt Rom gerettet haben: In der Nacht schnatterten sie so laut, dass die Wächter feindliche Soldaten bemerkten.",
"merke": "Die Hausgans stammt von der Graugans ab. Sie ist ein Wasservogel und Pflanzenfresser. Sie liefert Fleisch, Eier, Federn und Daunen und ist sehr wachsam.",
"ideen": "Bringe eine Feder und etwas Daune mit (zum Beispiel aus einem Kissen) und vergleiche sie. Erzähle die Geschichte von den Gänsen in Rom.",
})

# ====================================================================== Kaninchen
T.append({
"slug": "kaninchen", "titel": "Das Kaninchen",
"kurz": "Ein Fluchttier mit langen Ohren und ständig wachsenden Zähnen",
"familie": ("Rammler", "Häsin (Zibbe)", "Jungtier"),
"lead": "Kaninchen sind Haustiere und Nutztiere zugleich. Sie vermehren sich sehr schnell und liefern Fleisch und Fell.",
"abschnitte": [
("Herkunft", "<p>Das Hauskaninchen stammt vom <strong>Wildkaninchen</strong> ab. Wildkaninchen leben in Gruppen in unterirdischen <strong>Bauen</strong>. Vor etwa 1500 Jahren begann man in Klöstern, Kaninchen zu halten. Heute gibt es viele Rassen, von sehr kleinen Zwergkaninchen bis zu großen Rassen von mehreren Kilogramm.</p>"),
("Körperbau", "<p>Kaninchen haben ein weiches Fell, lange Ohren und kräftige Hinterbeine zum Hoppeln. Sie sind <strong>Fluchttiere</strong>: Ihre Augen sitzen seitlich am Kopf, so sehen sie fast rundherum. Mit den Ohren hören sie sehr gut. Die Schneidezähne wachsen ein Leben lang nach. Durch das Nagen an hartem Futter nutzen sie sich ab. Kaninchen sind keine Nagetiere, sondern gehören zu den <span class=\"fachwort\">Hasenartigen</span>.</p>"),
("Ernährung", "<p>Kaninchen sind <strong>Pflanzenfresser</strong>. Sie fressen vor allem Heu, Gras und Kräuter, dazu Gemüse und Zweige. Heu ist besonders wichtig, damit sich die Zähne abnutzen.</p>"),
("Fortpflanzung", "<p>Die Tragzeit dauert nur etwa <strong>30 Tage</strong>. Dann bringt die Häsin 4 bis 10 Junge zur Welt. Die Jungen sind <strong>nackt und blind</strong> und bleiben im Nest. Man nennt sie <span class=\"fachwort\">Nesthocker</span>. Eine Häsin kann mehrmals im Jahr Junge bekommen. Darum vermehren sich Kaninchen sehr schnell.</p>"),
("Haltung", "<p>Kaninchen sind gesellig und dürfen <strong>nie allein</strong> gehalten werden. Sie brauchen viel Platz zum Hoppeln, Verstecke und etwas zum Buddeln. Ein kleiner Käfig reicht nicht aus. Ideal ist ein großes Gehege mit Auslauf.</p>"),
("Nutzen für den Menschen", "<p>Kaninchen liefern <strong>Fleisch</strong>, das sehr mager ist, und <strong>Fell</strong>. Von Angorakaninchen gewinnt man sehr weiche <strong>Angorawolle</strong>. Viele Kaninchen werden heute als <strong>Haustiere</strong> gehalten.</p>"),
],
"lead_e": "Das Kaninchen hat lange Ohren. Es ist Haustier und Nutztier.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist das <strong>Wildkaninchen</strong>.", "Wildkaninchen wohnen in Höhlen unter der Erde."]),
("Wie sieht es aus?", ["Kaninchen haben <strong>lange Ohren</strong> und weiches Fell.", "Die Hinterbeine sind stark.", "Die Zähne <strong>wachsen immer weiter</strong>."]),
("Was frisst es?", ["<strong>Heu</strong>, Gras, Kräuter und Gemüse", "Heu ist wichtig für die Zähne."]),
("Junge Tiere", ["Die Häsin ist nur <strong>30 Tage</strong> trächtig.", "Sie bekommt viele Junge auf einmal.", "Die Jungen sind nackt und blind."]),
("Wo lebt es?", ["im <strong>Gehege</strong> mit viel Platz", "Kaninchen dürfen <strong>nie allein</strong> leben.", "Sie brauchen Verstecke."]),
("Was bekommen wir von ihm?", ["<strong>Fleisch</strong>", "<strong>Fell</strong> und weiche Wolle", "Viele Kaninchen sind <strong>Haustiere</strong>."]),
],
"wusstest": "Kaninchen fressen einen Teil ihres eigenen Kots noch einmal. Das klingt eklig, ist aber wichtig: So holen sie die letzten Nährstoffe aus ihrem Futter.",
"merke": "Das Hauskaninchen stammt vom Wildkaninchen ab. Es ist ein Pflanzenfresser und Fluchttier. Die Jungen sind Nesthocker. Kaninchen liefern Fleisch und Fell und sind beliebte Haustiere.",
"ideen": "Vergleiche Kaninchen und Hase (zum Beispiel: Wie kommen die Jungen zur Welt?). Zeige ein Bild von einem artgerechten Gehege.",
})

# ====================================================================== Ente
T.append({
"slug": "ente", "titel": "Die Ente",
"kurz": "Ein Wasservogel mit wasserdichtem Gefieder",
"familie": ("Erpel", "Ente", "Küken"),
"lead": "Enten sind gesellige Wasservögel. Sie schwimmen sehr gut und liefern Fleisch, Eier und Daunen.",
"abschnitte": [
("Herkunft", "<p>Die meisten Hausenten stammen von der <strong>Stockente</strong> ab. Sie ist die häufigste Wildente bei uns und lebt an fast jedem Teich. Bei der Stockente hat das Männchen, der <strong>Erpel</strong>, einen grün schillernden Kopf. Das Weibchen ist braun gefleckt und gut getarnt. Durch Züchtung entstanden viele Rassen, zum Beispiel die weiße Pekingente.</p>"),
("Körperbau", "<p>Enten sind <strong>Wasservögel</strong> und gehören wie die Gänse zu den <span class=\"fachwort\">Entenvögeln</span>. Sie haben einen breiten, flachen <strong>Schnabel</strong> und Füße mit <strong>Schwimmhäuten</strong>, die sie wie Paddel benutzen. An der Schwanzwurzel sitzt die <strong>Bürzeldrüse</strong>. Mit ihrem Fett reibt die Ente ihre Federn ein. Dadurch wird das Gefieder <strong>wasserdicht</strong>.</p>"),
("Ernährung", "<p>Enten sind <strong>Allesfresser</strong>. Sie fressen Wasserpflanzen, Samen, Körner, Insekten, Würmer und Schnecken. Zum Fressen tauchen sie oft nur mit dem Kopf unter und strecken den Hinterleib in die Höhe. Das nennt man <strong>Gründeln</strong>. Mit dem Schnabel seihen sie kleine Nahrungsteile aus dem Wasser.</p>"),
("Fortpflanzung", "<p>Die Ente legt ihre Eier in ein Nest am Boden und brütet sie etwa <strong>28 Tage</strong> lang aus. Die Küken können sofort laufen und schwimmen. Sie folgen ihrer Mutter überallhin.</p>"),
("Haltung", "<p>Enten brauchen <strong>Wasser</strong> zum Schwimmen und Baden, eine Wiese und einen Stall für die Nacht. Sie leben gerne in Gruppen. Eine besondere Rasse ist die <strong>Laufente</strong>: Sie läuft aufrecht wie eine Flasche und frisst in Gärten Schnecken.</p>"),
("Nutzen für den Menschen", "<p>Enten liefern <strong>Fleisch</strong> und <strong>Eier</strong>. Ihre weichen <strong>Daunen</strong> werden als Füllung für Bettdecken und Jacken genutzt. Laufenten helfen in Gärten gegen Schnecken.</p>"),
],
"lead_e": "Die Ente ist ein Wasservogel. Sie schwimmt sehr gut.",
"einfach": [
("Woher kommt sie?", ["Der Vorfahre ist die <strong>Stockente</strong>.", "Stockenten leben an fast jedem Teich."]),
("Wie sieht sie aus?", ["Enten haben einen <strong>flachen Schnabel</strong>.", "Sie haben <strong>Schwimmhäute</strong> an den Füßen.", "Ihre Federn sind <strong>wasserdicht</strong>.", "Der <strong>Erpel</strong> hat oft einen grünen Kopf."]),
("Was frisst sie?", ["Pflanzen, Körner, Insekten und Schnecken", "Enten tauchen mit dem Kopf unter. Das heißt <strong>Gründeln</strong>."]),
("Junge Tiere", ["Die Ente brütet die Eier 4 Wochen aus.", "Die <strong>Küken</strong> können sofort schwimmen."]),
("Wo lebt sie?", ["an einem <strong>Teich</strong> oder mit einer Wasserstelle", "nachts im Stall", "Enten leben in einer Gruppe."]),
("Was bekommen wir von ihr?", ["<strong>Fleisch</strong> und <strong>Eier</strong>", "<strong>Daunen</strong> für Bettdecken", "Laufenten fressen Schnecken im Garten."]),
],
"wusstest": "Entenküken folgen dem ersten Lebewesen, das sie nach dem Schlüpfen sehen. Meistens ist das die Mutter. Das nennt man <strong>Prägung</strong>.",
"merke": "Die Hausente stammt von der Stockente ab. Sie ist ein Wasservogel mit Schwimmhäuten und wasserdichtem Gefieder. Sie liefert Fleisch, Eier und Daunen.",
"ideen": "Zeige mit einem Versuch, wie Fett Federn wasserdicht macht: Wassertropfen perlen von einer eingefetteten Feder ab. Zeige Bilder von Erpel und Ente.",
})

# ====================================================================== Pferd
T.append({
"slug": "pferd", "titel": "Das Pferd",
"kurz": "Ein schnelles Fluchttier, das früher die wichtigste Arbeitskraft war",
"familie": ("Hengst", "Stute", "Fohlen"),
"lead": "Pferde haben die Geschichte der Menschen stark geprägt. Lange Zeit waren sie die wichtigsten Helfer bei der Arbeit und beim Reisen.",
"abschnitte": [
("Herkunft", "<p>Das Hauspferd stammt vom <strong>Wildpferd</strong> ab. Wildpferde lebten in großen Herden in den Steppen Europas und Asiens. Vor etwa 5000 Jahren begannen Menschen, Pferde zu zähmen. Durch Züchtung entstanden viele Rassen: schwere <strong>Kaltblüter</strong> für schwere Arbeit, schnelle <strong>Warmblüter</strong> und <strong>Vollblüter</strong> zum Reiten und kleine <strong>Ponys</strong>.</p>"),
("Körperbau", "<p>Pferde haben lange, kräftige Beine und können sehr schnell und ausdauernd laufen. An jedem Bein haben sie nur eine Zehe mit einem großen <strong>Huf</strong>. Sie sind <span class=\"fachwort\">Unpaarhufer</span>. Die Augen sitzen seitlich am Kopf. So sehen Pferde fast rundherum. Ihre beweglichen Ohren drehen sie in die Richtung von Geräuschen.</p>"),
("Ernährung", "<p>Pferde sind <strong>Pflanzenfresser</strong>. Sie fressen Gras, Heu und Hafer. Sie sind keine Wiederkäuer. Ihr Magen ist klein. Deshalb fressen Pferde über den Tag verteilt viele kleine Portionen, insgesamt viele Stunden am Tag.</p>"),
("Fortpflanzung", "<p>Nach etwa <strong>11 Monaten</strong> Tragzeit bringt die Stute meist ein <strong>Fohlen</strong> zur Welt. Schon nach etwa einer Stunde kann es stehen und laufen. So kann es mit der Herde mithalten.</p>"),
("Verhalten und Haltung", "<p>Pferde sind <strong>Fluchttiere</strong> und <strong>Herdentiere</strong>. Bei Gefahr rennen sie weg. In der Herde fühlen sie sich sicher. Pferde brauchen deshalb andere Pferde, eine Weide mit viel Auslauf, einen Stall oder Unterstand und regelmäßige Pflege der Hufe und des Fells.</p>"),
("Nutzen für den Menschen", "<p>Früher zogen Pferde Pflüge, Kutschen und Wagen. Heute haben Maschinen diese Arbeit übernommen. Pferde werden vor allem zum <strong>Reiten</strong> und im <strong>Sport</strong> genutzt, zum Beispiel beim Springreiten. Bei der <strong>Reittherapie</strong> helfen sie Menschen mit Krankheiten oder Behinderungen. In manchen Ländern werden auch Pferdemilch und Pferdefleisch genutzt.</p>"),
],
"lead_e": "Das Pferd ist groß und schnell. Viele Menschen reiten auf Pferden.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist das <strong>Wildpferd</strong>.", "Wildpferde lebten in großen Herden."]),
("Wie sieht es aus?", ["Pferde haben <strong>lange Beine</strong>.", "An jedem Bein ist ein <strong>Huf</strong>.", "Die Augen sind an der Seite vom Kopf.", "Pferde haben eine <strong>Mähne</strong>."]),
("Was frisst es?", ["Gras, Heu und Hafer", "Pferde fressen viele kleine Portionen am Tag."]),
("Junge Tiere", ["Die Stute ist <strong>11 Monate</strong> trächtig.", "Dann kommt ein <strong>Fohlen</strong> zur Welt.", "Das Fohlen kann nach einer Stunde laufen."]),
("Wo lebt es?", ["auf der <strong>Weide</strong> und im <strong>Stall</strong>", "Pferde leben in einer <strong>Herde</strong>.", "Bei Gefahr laufen sie weg. Pferde sind <strong>Fluchttiere</strong>."]),
("Was bekommen wir von ihm?", ["Man kann auf Pferden <strong>reiten</strong>.", "Früher haben Pferde Kutschen und Pflüge <strong>gezogen</strong>.", "Pferde helfen kranken Menschen beim Therapie-Reiten."]),
],
"wusstest": "Der frühe Vorfahre aller Pferde lebte vor etwa 50 Millionen Jahren. Dieses <strong>Urpferdchen</strong> war nur so groß wie ein Fuchs und hatte an den Vorderbeinen vier Zehen.",
"merke": "Das Hauspferd stammt vom Wildpferd ab. Es ist ein Pflanzenfresser, Fluchttier und Herdentier. Früher war es ein wichtiges Arbeitstier, heute wird es vor allem zum Reiten genutzt.",
"ideen": "Zeige Bilder von einem Kaltblüter, einem Warmblüter und einem Pony. Zeige, wie das Urpferdchen ausgesehen hat.",
})

# ====================================================================== Alpaka
T.append({
"slug": "alpaka", "titel": "Das Alpaka",
"kurz": "Ein Wolllieferant aus den Bergen Südamerikas",
"familie": ("Hengst", "Stute", "Fohlen (Cria)"),
"lead": "Alpakas kommen aus den Hochgebirgen Südamerikas. Wegen ihrer weichen Wolle und ihres ruhigen Wesens werden sie heute auch bei uns gehalten.",
"abschnitte": [
("Herkunft", "<p>Das Alpaka stammt vom <strong>Vikunja</strong> ab, einem wilden Tier aus den <strong>Anden</strong>. Das ist ein Hochgebirge in Südamerika. Die Menschen in Peru und Bolivien halten Alpakas schon seit tausenden Jahren. Alpakas sind eng mit den größeren <strong>Lamas</strong> verwandt. Beide gehören zu den <span class=\"fachwort\">Kamelartigen</span>.</p>"),
("Körperbau", "<p>Alpakas haben einen langen Hals, große Augen und spitze Ohren. Ihr Körper ist von dichter, weicher <strong>Wolle</strong> bedeckt. Sie gibt es in vielen Naturfarben von Weiß über Braun bis Schwarz. Alpakas haben keine Hufe. An den Füßen haben sie zwei Zehen mit Nägeln und weichen <strong>Sohlenpolstern</strong>. Damit schonen sie den Boden.</p>"),
("Ernährung", "<p>Alpakas sind <strong>Pflanzenfresser</strong> und fressen vor allem Gras und Heu. Sie brauchen nur wenig Futter. Wie Rinder kauen sie ihre Nahrung wieder, ihr Magen hat aber nur drei Abschnitte. Oben im Maul haben sie keine Schneidezähne, sondern eine harte Kauplatte. So beißen sie Gras ab, ohne es mit den Wurzeln auszureißen.</p>"),
("Fortpflanzung", "<p>Die Tragzeit dauert etwa <strong>11 Monate</strong>. Dann bringt die Stute meist ein einziges Jungtier zur Welt. Es heißt <strong>Cria</strong>. Es kann schon nach kurzer Zeit stehen und laufen.</p>"),
("Verhalten und Haltung", "<p>Alpakas sind <strong>Herdentiere</strong> und dürfen nie allein leben. Sie brauchen eine Weide und einen Unterstand. Wenn sie sich ärgern, können Alpakas <strong>spucken</strong>. Meist spucken sie aber andere Alpakas an, zum Beispiel im Streit ums Futter, und nur selten Menschen. Eine Herde benutzt gemeinsame Toilettenplätze.</p>"),
("Nutzen für den Menschen", "<p>Alpakas werden vor allem wegen ihrer <strong>Wolle</strong> gehalten. Sie ist sehr weich und warm. Weil sie kein Wollfett enthält, kratzt sie kaum. Alpakas werden einmal im Jahr geschoren. In Südamerika wird auch ihr Fleisch gegessen. Bei uns begleiten Alpakas Wanderungen oder werden bei der <strong>Tiertherapie</strong> eingesetzt.</p>"),
],
"lead_e": "Das Alpaka kommt aus Südamerika. Es hat sehr weiche Wolle.",
"einfach": [
("Woher kommt es?", ["Der Vorfahre ist das <strong>Vikunja</strong>.", "Es kommt aus den <strong>Anden</strong>, einem Gebirge in Südamerika.", "Das Alpaka ist mit dem <strong>Lama</strong> verwandt."]),
("Wie sieht es aus?", ["Alpakas haben einen <strong>langen Hals</strong>.", "Sie haben dichte, weiche <strong>Wolle</strong> in vielen Farben.", "Sie haben keine Hufe, sondern weiche Füße."]),
("Was frisst es?", ["Gras und Heu", "Alpakas brauchen nur wenig Futter."]),
("Junge Tiere", ["Die Stute ist <strong>11 Monate</strong> trächtig.", "Sie bekommt ein Junges. Es heißt <strong>Cria</strong>."]),
("Wo lebt es?", ["auf der <strong>Weide</strong> mit Unterstand", "Alpakas leben in einer <strong>Herde</strong>.", "Wenn sie sich ärgern, <strong>spucken</strong> sie."]),
("Was bekommen wir von ihm?", ["weiche, warme <strong>Wolle</strong>", "Alpakas begleiten Menschen beim Wandern."]),
],
"wusstest": "Alpakawolle gibt es in über 20 Naturfarben. Man muss sie also oft gar nicht färben.",
"merke": "Das Alpaka stammt vom Vikunja aus den Anden ab und gehört zu den Kamelartigen. Es ist ein genügsamer Pflanzenfresser und Herdentier. Es liefert sehr weiche, warme Wolle.",
"ideen": "Zeige auf einer Weltkarte, wo die Anden liegen. Vergleiche Alpaka und Lama auf Bildern.",
})


INFOTEXTE = []
for _t in T:
    Z.SYMBOLE["it-" + _t["slug"]] = SYMBOL_FKT[_t["slug"]]()
    _t["symbol_name"] = "it-" + _t["slug"]
    _t["inhalt"] = f"""
<div class="fassung-wahl nicht-drucken" role="group" aria-label="Textfassung wählen">
  <button type="button" class="knopf" data-fassung="ausfuehrlich" aria-pressed="true">Ausführlich</button>
  <button type="button" class="knopf" data-fassung="einfach" aria-pressed="false">Einfache Sprache</button>
</div>
<div class="fassung" data-fassung="ausfuehrlich">
{_fassung_a(_t)}
</div>
<div class="fassung" data-fassung="einfach">
{_fassung_e(_t)}
</div>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>{_t["wusstest"]}</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>{_t["merke"]}</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>{_t["ideen"]}</p></div>
"""
    INFOTEXTE.append(_t)
