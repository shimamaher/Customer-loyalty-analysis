Online Sales Data Analysis 📊
Eine Python-Anwendung zur Analyse von Online-Verkaufsdaten mit Fokus auf Kundenloyalität, zeitliche Kaufmuster und Produktperformance.
📋 Inhaltsverzeichnis

Über das Projekt
Features
Voraussetzungen
Installation
Verwendung
Projektstruktur
Ausgabe
Datenformat

🎯 Über das Projekt
Dieses Projekt analysiert Online-Verkaufsdaten und erstellt umfassende Berichte über:

Kundenloyalität (RFM-Analyse mit Bronze/Silver/Gold-Segmenten)
Zeitliche Kaufmuster (nach Stunde, Wochentag, Monat)
Produktperformance (Top 10 meistverkaufte Produkte)
Statistische Zusammenfassungen pro Kundensegment

✨ Features
Datenverarbeitung

✅ Automatische Datenbereinigung und Validierung
✅ Konvertierung von Datumsformaten und Datentypen
✅ Filterung ungültiger Einträge (negative Werte, fehlende IDs)

Analysen

📊 RFM-Analyse: Recency, Frequency, Monetary
🏆 Kundensegmentierung: Bronze, Silver, Gold
⏰ Zeitanalyse: Beste Verkaufsstunden, -tage und -monate
🛍️ Produktanalyse: Top-Seller Identifikation

Visualisierungen

📈 8 interaktive Plots zur Datenvisualisierung
🎨 Farbcodierte Kundensegmente
📉 Histogramme und Balkendiagramme

🔧 Voraussetzungen

Python 3.7 oder höher
pip (Python Package Manager)

📦 Installation
1. Repository klonen oder Datei herunterladen
bash# Falls Git verwendet wird
git clone <repository-url>
cd <projekt-ordner>
2. Erforderliche Bibliotheken installieren
bashpip install pandas matplotlib
Oder mit requirements.txt (falls vorhanden):
bashpip install -r requirements.txt
3. Daten vorbereiten
Stellen Sie sicher, dass die Datei online_sales_data.csv im gleichen Verzeichnis wie das Skript liegt.
🚀 Verwendung
Einfache Ausführung
bashpython sales_analysis.py
Beispiel mit eigener Datei
python# Im Skript anpassen:
df = datei_laden('ihre_datei.csv')
Erwartete Ausgabe
Das Programm erstellt:

Konsolen-Ausgabe mit statistischen Zusammenfassungen
Zwei Visualisierungsfenster mit insgesamt 8 Plots

Beispiel Konsolen-Ausgabe:
[OK] Datei geladen: 541909 Zeilen
[OK] Daten bereinigt: 397924 Zeilen übrig
[OK] Zeitliche Merkmale hinzugefügt
[OK] Kundenloyalität analysiert
   - Gold-Kunden: 1434
   - Silver-Kunden: 1434
   - Bronze-Kunden: 1434

============================================================
ZEITLICHE KAUFMUSTER
============================================================
[*] Beste Verkaufsstunde: 12:00 Uhr (3087 Bestellungen)
[*] Bester Verkaufsmonat: Nov (2749 Bestellungen)
============================================================
📁 Projektstruktur
projekt-ordner/
│
├── sales_analysis.py          # Hauptskript
├── online_sales_data.csv      # Eingabedaten (CSV-Format)
├── README.md                  # Diese Datei
└── requirements.txt           # Python-Abhängigkeiten (optional)
Code-Struktur
Das Skript ist modular aufgebaut:
Funktion/KlasseBeschreibungdatei_laden()Lädt CSV-Datei mit UTF-8 Encodingdaten_saeubern()Bereinigt Daten (NA-Werte, negative Zahlen)zeitliche_merkmale_hinzufuegen()Extrahiert Jahr, Monat, Wochentag, StundeKundenLoyalitaetKlasse für RFM-Analyse und Segmentierungkaufmuster_zeitlich_analysieren()Analysiert zeitliche Verkaufsmustertop_produkte_analysieren()Identifiziert Top-Sellerplot_kundenloyalitaet()Erstellt 4 Plots zur Kundenloyalitätplot_zeitliche_muster()Erstellt 4 Plots zu zeitlichen Mustern
📊 Ausgabe
Visualisierungen
Fenster 1: Kundenloyalität Analyse

Verteilung der Kaufhäufigkeit
Loyalitätssegmente (Bronze/Silver/Gold)
Gesamtumsatz pro Segment
Verteilung des Kundenumsatzes

Fenster 2: Zeitliche Kaufmuster & Produkte

Bestellungen nach Wochentag
Bestellungen nach Monat
Bestellungen nach Tageszeit
Top 10 Produkte

Statistische Berichte
Das Programm gibt folgende Statistiken aus:

Gesamtanzahl der Kunden
Durchschnittliche Bestellungen pro Kunde
Gesamtumsatz
Durchschnittlicher Umsatz pro Kunde
Top 20 loyalste Kunden
Detaillierte Statistik nach Loyalitätssegment

📄 Datenformat
Erforderliche CSV-Spalten
Die Eingabedatei muss folgende Spalten enthalten:
SpalteTypBeschreibungCustomerIDIntegerEindeutige Kunden-IDInvoiceNoStringBestellnummerInvoiceDateStringDatum im Format DD.MM.YYYY HH:MMQuantityIntegerBestellmenge (positiv)UnitPriceFloatEinzelpreis (positiv)DescriptionStringProduktbeschreibung
Beispiel CSV-Format
csvInvoiceNo;CustomerID;InvoiceDate;Quantity;UnitPrice;Description
536365;17850;01.12.2010 08:26;6;2,55;WHITE HANGING HEART T-LIGHT HOLDER
536365;17850;01.12.2010 08:26;6;3,39;WHITE METAL LANTERN
Wichtig:

Trennzeichen: Semikolon (;)
Dezimaltrennzeichen: Komma (,)
Encoding: UTF-8

🔍 RFM-Analyse Erklärung
Das Projekt verwendet die RFM-Methode zur Kundensegmentierung:

R (Recency): Tage seit dem letzten Kauf (niedriger = besser)
F (Frequency): Anzahl der Bestellungen (höher = besser)
M (Monetary): Gesamtumsatz des Kunden (höher = besser)

Segmentierung
Kunden werden basierend auf Frequency in drei Segmente eingeteilt:

🥉 Bronze: Untere 33% (Gelegenheitskäufer)
🥈 Silver: Mittlere 33% (Regelmäßige Kunden)
🥇 Gold: Obere 33% (Treueste Kunden)

💡 Anpassungsmöglichkeiten
Top-Produkte Anzahl ändern
pythontop_10_produkte = top_produkte_analysieren(df, anzahl=20)  # Für Top 20
Andere Datei laden
pythondf = datei_laden('andere_datei.csv')
Segmentierung anpassen
In der Klasse KundenLoyalitaet können die Quantile geändert werden:
python# Für 4 Segmente statt 3:
q25 = self.loyalitaet_tabelle['Frequency'].quantile(0.25)
q50 = self.loyalitaet_tabelle['Frequency'].quantile(0.50)
q75 = self.loyalitaet_tabelle['Frequency'].quantile(0.75)
📝 Hinweise

Das Programm filtert automatisch ungültige Daten (negative Werte, fehlende IDs)
Visualisierungen werden in separaten Fenstern angezeigt
Die Ausführung kann je nach Datengröße einige Sekunden dauern
Bei sehr großen Dateien (>1 Million Zeilen) kann die Verarbeitung länger dauern

🐛 Troubleshooting
Problem: UnicodeDecodeError
Lösung: Überprüfen Sie das Encoding Ihrer CSV-Datei. Falls UTF-8 nicht funktioniert:
pythondf = datei_laden('online_sales_data.csv')  # In Funktion encoding ändern
# encoding='utf-8' → encoding='cp1252' oder encoding='latin1'
Problem: Plots werden nicht angezeigt
Lösung: Stellen Sie sicher, dass matplotlib korrekt installiert ist:
bashpip install --upgrade matplotlib
Problem: "Datei nicht gefunden"
Lösung: Überprüfen Sie, dass die CSV-Datei im gleichen Verzeichnis liegt:
bash# Aktuelles Verzeichnis anzeigen
pwd  # Linux/Mac
cd   # Windows

# Dateien auflisten
ls   # Linux/Mac
dir  # Windows
📧 Support
Bei Fragen oder Problemen:

Überprüfen Sie die Fehlermeldung in der Konsole
Stellen Sie sicher, dass alle Voraussetzungen erfüllt sind
Prüfen Sie das CSV-Datenformat

📄 Lizenz
Dieses Projekt steht unter der MIT-Lizenz - siehe LICENSE Datei für Details.

Entwickelt mit Python 🐍 | Analyse mit Pandas 🐼 | Visualisierung mit Matplotlib 📊