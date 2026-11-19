# Biologie Klasse 5

Lernumgebung für den Biologieunterricht in Klasse 5 (Realschule NRW, Kernlehrplan Biologie, Inhaltsfeld „Tiere und Pflanzen in Lebensräumen“): Lerntexte, druckbare Aufgaben, interaktive Übungen und Modelle. Alle Texte und Zeichnungen sind selbst erstellt. Die Seiten laden nichts von außen und speichern keine Daten.

## Die sechs Reihen

1. **Biologie: die Lehre vom Leben**: Kennzeichen des Lebendigen, Forscherweg und Versuchsprotokoll, Lupe und biologische Zeichnung, Wirbeltiere und Wirbellose, Bestimmungsschlüssel *(fertig)*
2. **Haustiere und Nutztiere**: Vom Wolf zum Hund, Körpersprache, Katze, Rind und Wiederkäuer, Huhn und Eiercode, artgerechte Tierhaltung *(fertig)*
3. **Wirbeltiere in ihren Lebensräumen**: Fische, Amphibien, Reptilien, Vögel und Fliegen, Säugetiere und ihre Angepasstheiten *(fertig)*
4. **Blütenpflanzen**: Aufbau der Pflanze, Blüte, Bestäubung und Befruchtung, Verbreitung von Früchten und Samen, Keimung *(fertig)*
5. **Nutzpflanzen**: Getreide, Kartoffel, Obst und Gemüse, Züchtung *(fertig)*
6. **Lebensraum vor der Haustür und Naturschutz**: Wiese, Hecke, Nahrungsketten und -netze, Naturschutz *(fertig)*

## Reihen freischalten

In `freigabe.json` steht für jede Reihe `true` (sichtbar) oder `false` (gesperrt). Datei auf GitHub bearbeiten, Wert ändern, speichern. Nach etwa zwei Minuten ist die Website aktualisiert. Gesperrte Reihen zeigen nur einen Hinweis, ihre Inhalte werden nicht veröffentlicht.

## Aufbau

- `werkzeug/bauen.py` erzeugt alle Seiten (`cd werkzeug && python3 bauen.py`).
- `werkzeug/reiheN_texte.py`: Lerntexte, `werkzeug/reiheN_rest.py`: Aufgaben, Übungen und Modellseiten, `werkzeug/zeichnungen*.py`: Zeichnungen (N = 1 bis 6).
- `ALLE_FREI=1 python3 bauen.py` baut zum Ansehen alle Reihen, unabhängig von `freigabe.json`. Vor dem Hochladen normal bauen.
- `assets/uebungen.js`: Übungstypen (Quiz, Zuordnen, Sortieren, Lückentext, Reihenfolge, Schreibtraining). Prüfen und Lösung sind erst möglich, wenn alles bearbeitet ist.
- `assets/reihe1.js` bis `assets/reihe6.js`: Modelle der Reihen, zum Beispiel Lupensuche, Körpersprache des Hundes, Schwimmblase, Blüte erkunden, Keimungsversuch, Mais züchten, Nahrungsnetz und Mähen.
