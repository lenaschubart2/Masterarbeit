# Masterarbeit - Crossmodale Emotionsverarbeitung

## 📚 Überblick
Diese Masterarbeit untersucht die crossmodale Übertragung emotionaler Inhalte zwischen visuellen und haptischen Stimuli mittels fNIRS-Messungen.

## 🗂️ Projektstruktur
```
Masterarbeit Final/
├── chapters/           # LaTeX-Kapitel
│   ├── introduction.tex
│   ├── theorie.tex     # Theoretische Grundlagen
│   ├── konzept.tex     # Methodik und Systemarchitektur
│   ├── Auswertung.tex
│   └── Fazit.tex
├── figures/            # Abbildungen und Diagramme
├── bibliography/       # Literaturverzeichnis
├── externalsources/    # Externe Quellen (PDFs)
├── style/             # LaTeX-Styles
└── main.tex           # Hauptdokument
```

## 🔄 Automatisches Backup-System

### ✅ Eingerichtet
- **GitHub-Repository:** https://github.com/lenaschubart2/Masterarbeit.git
- **Automatische Backups:** Alle 30 Minuten
- **Manuelles Backup:** `./auto_backup.sh`

### 📋 Backup-Funktionen
- ✅ Automatische Git-Commits mit Zeitstempel
- ✅ Push zu GitHub
- ✅ Logging aller Backup-Aktivitäten
- ✅ Fehlerbehandlung bei Netzwerkproblemen

### 🛠️ Manuelle Befehle
```bash
# Manuelles Backup ausführen
./auto_backup.sh

# Status prüfen
git status

# Letzte Änderungen anzeigen
git log --oneline -5
```

## 📖 Kompilierung
```bash
# LaTeX-Dokument kompilieren
pdflatex main.tex
pdflatex main.tex  # Zweimal für Referenzen
```

## 🔧 Technische Details
- **LaTeX-Engine:** pdfLaTeX
- **Bibliographie:** BibLaTeX mit APA-Style
- **Versionierung:** Git mit automatischen Backups
- **Backup-Intervall:** 30 Minuten

## 📞 Support
Bei Problemen mit dem Backup-System:
1. Prüfen Sie die Log-Dateien: `backup.log` und `backup_error.log`
2. Testen Sie die Internetverbindung
3. Führen Sie ein manuelles Backup aus: `./auto_backup.sh`

---
**Letztes Update:** $(date)
**Status:** ✅ Automatisches Backup-System aktiv
