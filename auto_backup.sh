#!/bin/bash

# Automatisches Backup-Skript für Masterarbeit
# Führt automatisch Git-Commits und Push durch

echo "🔄 Starte automatisches Backup der Masterarbeit..."

# Zum Projektverzeichnis wechseln
cd "$(dirname "$0")"

# Status prüfen
if git diff --quiet && git diff --cached --quiet; then
    echo "✅ Keine Änderungen vorhanden - Backup nicht nötig"
    exit 0
fi

# Alle Änderungen hinzufügen
echo "📁 Füge alle Änderungen hinzu..."
git add .

# Commit mit Zeitstempel erstellen
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
echo "💾 Erstelle Commit..."
git commit -m "Automatisches Backup: $TIMESTAMP"

# Push zu GitHub
echo "🚀 Pushe zu GitHub..."
git push origin main

if [ $? -eq 0 ]; then
    echo "✅ Backup erfolgreich abgeschlossen!"
    echo "📅 Zeitstempel: $TIMESTAMP"
else
    echo "❌ Fehler beim Push - Überprüfen Sie Ihre Internetverbindung"
    exit 1
fi 