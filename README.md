# Biologie Klasse 5

Lernumgebung für den Biologieunterricht in Klasse 5 (Realschule NRW, Kernlehrplan Biologie, Inhaltsfeld „Tiere und Pflanzen in Lebensräumen“): Lerntexte, druckbare Aufgaben, interaktive Übungen und Modelle. Alle Texte und Zeichnungen sind selbst erstellt. Die Seiten laden nichts von außen und speichern keine Daten.

## Die sechs Reihen

1. **Biologie: die Lehre vom Leben**: Kennzeichen des Lebendigen, Forscherweg und Versuchsprotokoll, Lupe und biologische Zeichnung, Wirbeltiere und Wirbellose, Bestimmungsschlüssel *(fertig)*
2. **Haustiere und Nutztiere** *(in Vorbereitung)*
3. **Wirbeltiere in ihren Lebensräumen** *(in Vorbereitung)*
4. **Blütenpflanzen** *(in Vorbereitung)*
5. **Nutzpflanzen** *(in Vorbereitung)*
6. **Lebensraum vor der Haustür und Naturschutz** *(in Vorbereitung)*

## Reihen freischalten

In `freigabe.json` steht für jede Reihe `true` (sichtbar) oder `false` (gesperrt). Datei auf GitHub bearbeiten, Wert ändern, speichern. Nach etwa zwei Minuten ist die Website aktualisiert. Gesperrte Reihen zeigen nur einen Hinweis, ihre Inhalte werden nicht veröffentlicht.

## Aufbau

- `werkzeug/bauen.py` erzeugt alle Seiten (`cd werkzeug && python3 bauen.py`).
- `werkzeug/reihe1_texte.py`: Lerntexte, `werkzeug/reihe1_rest.py`: Aufgaben, Übungen und Modellseiten, `werkzeug/zeichnungen*.py`: Zeichnungen.
- `assets/uebungen.js`: Übungstypen (Quiz, Zuordnen, Sortieren, Lückentext, Reihenfolge, Schreibtraining). Prüfen und Lösung sind erst möglich, wenn alles bearbeitet ist.
- `assets/reihe1.js`: Modelle der Reihe 1 (Lebt das?, Bodentiere bestimmen, Lupensuche).
