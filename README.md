# Masterarbeit: Crossmodale Emotionsübertragung

## 📋 Projektübersicht

Diese Masterarbeit untersucht die crossmodale Emotionsübertragung zwischen haptischer und visueller Stimulation mittels fNIRS (funktionelle Nahinfrarotspektroskopie).

## 📁 Projektstruktur

```
Masterarbeit Final/
├── chapters/           # LaTeX-Kapitel
│   ├── Abstract.tex
│   ├── introduction.tex
│   ├── theorie.tex
│   ├── konzept.tex
│   ├── Auswertung.tex
│   ├── discussion.tex
│   ├── Limitation.tex
│   └── Fazit.tex
├── figures/            # Abbildungen
├── bibliography/       # Literaturverzeichnis
├── style/             # LaTeX-Styles
├── externalsources/   # Externe Quellen
└── main.tex          # Hauptdokument
```

## 🎯 Aktuelle Status

### ✅ Abgeschlossen:
- **Theoretische Grundlagen** (theorie.tex)
- **Methodisches Konzept** (konzept.tex) - wissenschaftlich fundiert überarbeitet
- **Limitationen** (Limitation.tex) - umfassend dokumentiert
- **Deckblatt** - professionell gestaltet
- **Verzeichnisse** - aktualisiert

### 🔄 In Bearbeitung:
- **Auswertung** (Auswertung.tex)
- **Diskussion** (discussion.tex)
- **Fazit** (Fazit.tex)

## 📊 Verzeichnis-Aktualisierung

### Automatische Verzeichnisse:
Die folgenden Verzeichnisse werden automatisch von LaTeX generiert:

1. **Inhaltsverzeichnis** (`\tableofcontents`)
2. **Abbildungsverzeichnis** (`\listoffigures`)
3. **Tabellenverzeichnis** (`\listoftables`)

### Manuelle Aktualisierung:
Das **Abkürzungsverzeichnis** muss manuell aktualisiert werden:

```latex
% In main.tex, Abschnitt "Abkürzungsverzeichnis"
\textbf{NEUE_ABKÜRZUNG} -- Vollständige Bezeichnung\\
```

### Kompilierung für Verzeichnisse:
```bash
# Vollständige Kompilierung (inkl. Verzeichnisse)
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## 🎨 Deckblatt

Das Deckblatt wurde professionell gestaltet mit:

- **Titel**: Crossmodale Emotionsübertragung
- **Untertitel**: Eine fNIRS-Studie zur neuronalen Verarbeitung haptisch-visueller Emotionsstimulation
- **Institution**: Technische Hochschule Würzburg-Schweinfurt
- **Studiengang**: Angewandte Psychologie
- **Eidesstattliche Erklärung**: Standardformular

### Anpassungen erforderlich:
- `[Ihr Name]` → Ihren Namen eintragen
- `[Name des Betreuers]` → Namen des Betreuers eintragen
- `[Titel und Institution]` → Titel und Institution des Betreuers eintragen
- Logo der Hochschule (falls gewünscht) einkommentieren

## 📚 Literaturverwaltung

### Bibliographie-Datei:
- `bibliography/literatur.bib` - Hauptbibliographie

### Zitierweise:
- **APA-Stil** für alle Zitate
- **Harvard-System** für Literaturverzeichnis
- **Direkte Links** statt DOIs (nach Ihren Präferenzen)

## 🔧 Technische Details

### fNIRS-Parameter:
- **Sampling-Rate**: 7.8 Hz
- **Wellenlängen**: 690 nm, 830 nm
- **Kanal-Anzahl**: 20 pro Hemisphäre
- **Quellen-Detektor-Abstand**: 3 cm

### Experimentelles Design:
- **Block-Design**: 7 Blöcke pro Modalität
- **Stimulus-Dauer**: 2 Sekunden
- **Inter-Block-Intervall**: 15 Sekunden
- **Gesamtdauer**: 25-30 Minuten

### Statistische Power:
- **Stichprobengröße**: N = 30
- **Power**: 85% (f = 0.25, α = 0.05)
- **Effektgröße**: Mittlere Effekte erwartet

## 📝 Wichtige Hinweise

### Verzeichnis-Aktualisierung:
1. **Nach jeder Änderung** an Kapiteln kompilieren
2. **Mehrfache Kompilierung** für korrekte Verzeichnisse
3. **Abkürzungsverzeichnis** manuell prüfen und ergänzen

### Qualitätskontrolle:
- **Rechtschreibung** prüfen
- **Zitate** auf Vollständigkeit prüfen
- **Formatierung** konsistent halten
- **Seitenzahlen** korrekt

### Backup:
- **Automatisches Backup** via `auto_backup.sh`
- **Versionierung** empfohlen
- **Externe Sicherung** regelmäßig

## 🚀 Nächste Schritte

1. **Deckblatt vervollständigen** (Namen eintragen)
2. **Auswertung-Kapitel** bearbeiten
3. **Diskussion** entwickeln
4. **Fazit** formulieren
5. **Finale Überprüfung** aller Verzeichnisse

## 📞 Support

Bei Fragen zur LaTeX-Kompilierung oder Verzeichnis-Aktualisierung:
1. Mehrfache Kompilierung versuchen
2. LaTeX-Logs prüfen
3. Verzeichnis-Dateien löschen und neu generieren

---
**Letzte Aktualisierung**: $(date)
**Status**: Verzeichnisse aktualisiert, Deckblatt erstellt
