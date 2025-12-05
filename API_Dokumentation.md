# API- und Komponenten-Dokumentation

Diese Dokumentation beschreibt alle öffentlich nutzbaren Skripte, Makros und Komponenten dieses Repositoriums. Die Beispiele sind so gestaltet, dass sie direkt in der aktuellen Projektstruktur funktionieren.

## 1. Python-Komponente: `create_emotion_patterns.py`

### Zweck
Erzeugt die Abbildung `figures/emotion_specific_patterns.png`, welche haptische Stimulationsmuster mehreren Emotionen zuordnet. Das Skript generiert das Diagramm komplett prozedural.

### Abhängigkeiten
- Python ≥ 3.9
- `matplotlib`
- `numpy`

Installation (einmalig):
```bash
pip install matplotlib numpy
```

### Öffentliche Strukturen
- `emotions`: Dictionary, das Frequenzbereich, Vibrationsmuster, Farbe und Position pro Emotion festlegt.
- `amplitudes`, `positions`, `y_positions`: Arrays zur Darstellung relativer Intensitäten im unteren Diagrammbereich.
- Ausgabepfad: `figures/emotion_specific_patterns.png` (wird überschrieben, falls vorhanden).

### Ausführung
```bash
python create_emotion_patterns.py
```
Nach erfolgreichem Lauf erscheint die Statusmeldung `Emotion patterns diagram created successfully!` und die PNG-Datei wird neu erzeugt.

### Erweiterungsbeispiel
Neue Emotionen lassen sich hinzufügen, indem im `emotions`-Dictionary ein weiterer Eintrag ergänzt wird:
```python
emotions['Gelassenheit'] = {
    'freq': '40-60 Hz',
    'pattern': 'Langsam\nSinusförmig',
    'color': 'teal',
    'pos': (11, 4)
}
```
Anschließend das Skript erneut ausführen, damit der neue Block im Diagramm erscheint. Farben können frei gewählt werden; `pos` definiert die Mitte des Karten-Widgets innerhalb der Zeichenfläche (x ∈ [1,11], y ∈ [4,6]).

### Häufige Anpassungen
1. **Farbpalette ändern:** Die Matplotlib-Farbnamen oder Hex-Werte im Dictionary anpassen.
2. **Auflösung erhöhen:** Den `dpi`-Wert im `plt.savefig`-Aufruf erhöhen.
3. **Ausgabepfad ändern:** Den Dateinamen in `plt.savefig` ersetzen (z. B. `figures/patterns_v2.png`).

## 2. Shell-Komponente: `auto_backup.sh`

### Zweck
Automatisiert Git-Backups, indem alle Änderungen committed und auf `origin/main` gepusht werden. Eignet sich für manuelle Aufrufe oder Cronjobs.

### Ablauf
1. Läuft immer aus dem Projektstammverzeichnis (`cd $(dirname "$0")`).
2. Prüft, ob ungestagte oder gestagte Änderungen vorhanden sind (`git diff --quiet`).
3. Führt `git add .`, erstellt einen Commit mit Zeitstempel und pusht nach `origin main`.
4. Informiert bei Erfolg bzw. gibt einen Fehlerhinweis bei Push-Problemen aus.

### Voraussetzungen
- Git ist installiert und konfiguriert.
- Schreibrechte auf dem Remote `origin/main`.
- SSH- oder HTTPS-Anmeldedaten sind gespeichert, sodass kein interaktiver Prompt benötigt wird.

### Nutzung
```bash
chmod +x auto_backup.sh   # einmalig, falls noch nicht ausführbar
./auto_backup.sh
```

### Cron-Beispiel (täglich 20:00 Uhr)
```cron
0 20 * * * /workspace/auto_backup.sh >> /workspace/backup.log 2>&1
```
Empfehlung: Vor Einsatz im Cron einmal manuell testen, um sicherzustellen, dass keine interaktiven Git-Prompts auftreten.

### Anpassungspunkte
- **Branch wechseln:** `git push origin main` durch den gewünschten Branch ersetzen.
- **Commit-Text erweitern:** Zusätzliche Informationen zum Zeitstempel in Zeile 24 ergänzen.
- **Selective add:** Bei Bedarf `git add .` durch spezifische Pfade ersetzen.

## 3. LaTeX-Stile und Makros

### 3.1 `style/thesis.sty`

Der Stil kapselt alle Layout-, Typografie- und Kopf-/Fußzeilenanpassungen für das KOMA-Script-Dokument (`scrreprt`). Er sollte früh im Dokument geladen werden:
```latex
\usepackage{style/thesis}
```

#### Wichtige Features
- Times-New-Roman-Schrifteinstellung für Text und Formeln.
- Definierte Seitenränder (2,5 cm) und 1,5-zeiliger Zeilenabstand.
- Vollständige Kontrolle der Überschriften über `\RedeclareSectionCommand`.
- Einheitlicher Header mit Kapitel- bzw. Abschnittstitel und Seitenzahl.
- Standardisierte Float-Platzierung: Tabellen und Abbildungen verwenden zwangsweise `[H]` (keine automatische Verschiebung).
- JSON-Listing-Konfiguration über `listings` für strukturierte Daten.

#### Öffentliche Makros
- `\frontmatter`: Aktiviert römische Seitenzahlen und deaktiviert Kopf-/Fußzeilen (für Deckblatt, Verzeichnisse).
- `\mainmatter`: Schaltet auf arabische Seitenzahlen und reaktiviert Kopf-/Fußzeilen.
- `\afterfrontpage`: Manuelles Umschalten auf die Standard-Kopf-/Fußzeilen, falls das Frontmatter individuell aufgebaut wird.

Diese Makros werden bereits in `main.tex` genutzt:
```latex
\frontmatter
% ... Vorspann ...
\mainmatter
```

#### Nutzungsempfehlungen
- Eigene Farbschemata können über `\definecolor{thesisblue}{...}` überschrieben werden.
- Soll die starke Float-Bindung gelockert werden, einfach die `\floatplacement`-Sektion entfernen oder anpassen.
- Weitere Makros lassen sich am Ende der Datei (Kommentar „Custom environments and commands“) ergänzen.

### 3.2 `style/bibliography.sty`

Dieses Paket konfiguriert `biblatex` für APA-konforme Zitation und wird automatisch durch `style/thesis.sty` geladen. Eine separate `\usepackage{biblatex}`-Anweisung in `main.tex` ist daher nicht nötig.

#### Zentrale Einstellungen
- Backend `biber`, Stil `apa`, Sortierung `nyt`.
- `\ExecuteBibliographyOptions{autocite=inline}`: `\autocite` erzeugt parenthetische Zitate.
- `\let\cite\parencite`: `\cite` verhält sich wie `(Autor, Jahr)`.
- `\DeclareFieldFormat{doi}{...}`: DOIs werden klickbar ausgegeben.
- ISBN-Felder werden für die meisten Nicht-Buch-Typen entfernt, um APA-Anforderungen zu entsprechen.

#### Typische Verwendung
```latex
% In main.tex nach dem Laden der Styles
\addbibresource{bibliography/literatur.bib}
...
Laut \textcite{leder2023} ...
Weitere Details siehe \autocite{scholkmann2014}.
...
\printbibliography
```
`biber` muss als Backend verwendet werden:
```bash
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

#### Erweiterungen
- Weitere `.bib`-Dateien können mit zusätzlichen `\addbibresource`-Anweisungen eingebunden werden.
- Falls URLs generell verborgen werden sollen, kann in `style/bibliography.sty` eine `\DeclareFieldFormat{url}{}`-Regel ergänzt werden.

---

Mit diesen Informationen sind alle bereitgestellten Skripte und LaTeX-Komponenten dokumentiert. Weitere spezifische Anpassungen können direkt in den jeweiligen Dateien vorgenommen werden; relevante Einstiegspunkte sind in den oben genannten Abschnitten beschrieben.