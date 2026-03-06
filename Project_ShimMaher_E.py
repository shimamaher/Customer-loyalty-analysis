import pandas as pd
import matplotlib.pyplot as plt

# ====================================================================
# FUNKTION 1: Daten laden
# ====================================================================
def datei_laden(datei_pfad):
    """Lädt die Csv-Datei und gibt ein DataFrame zurück"""
    daten = pd.read_csv(datei_pfad, encoding='UTF-8', sep=";", decimal=',', engine='python', skip_blank_lines=True)
    print(f"[OK] Datei geladen: {len(daten)} Zeilen")
    return daten


# ====================================================================
# FUNKTION 2: Daten bereinigen (vereinfacht)
# ====================================================================
def daten_saeubern(daten):
    """
        Bereinigt die Daten in einfachen Schritten:
        1. Entfernt Zeilen ohne Kunden-ID
        2. Konvertiert Kunden-ID zu Ganzzahl
        3. Konvertiert Datum
        4. Behält nur positive Mengen und Preise
        5. Berechnet Gesamtpreis
        """
    bereinigte_daten = daten.copy()

    # Schritt 1: Zeilen ohne wichtige Felder entfernen
    wichtige_spalten = ['CustomerID', 'InvoiceNo', 'InvoiceDate', 'Quantity', 'UnitPrice']

    for spalte in wichtige_spalten:
        bereinigte_daten = bereinigte_daten[bereinigte_daten[spalte].notna()]

    # Schritt 2: Kunden-ID zu Ganzzahl konvertieren
    bereinigte_daten['CustomerID'] = pd.to_numeric(bereinigte_daten['CustomerID'], errors='coerce')
    bereinigte_daten = bereinigte_daten[bereinigte_daten['CustomerID'].notna()]
    bereinigte_daten['CustomerID'] = bereinigte_daten['CustomerID'].astype(int)

    # Schritt 3: Datum konvertieren
    bereinigte_daten['InvoiceDate'] = pd.to_datetime(bereinigte_daten['InvoiceDate'],
                                                     format='%d.%m.%Y %H:%M', errors='coerce')
    bereinigte_daten = bereinigte_daten[bereinigte_daten['InvoiceDate'].notna()]

    # Schritt 4: Nur positive Werte behalten
    bereinigte_daten = bereinigte_daten[
        (bereinigte_daten['Quantity'] > 0) &
        (bereinigte_daten['UnitPrice'] > 0)
        ].copy()

    # Schritt 5: Gesamtpreis berechnen
    if 'TotalPrice' not in bereinigte_daten.columns:
        bereinigte_daten['TotalPrice'] = bereinigte_daten['Quantity'] * bereinigte_daten['UnitPrice']

    print(f"[OK] Daten bereinigt: {len(bereinigte_daten)} Zeilen übrig")
    return bereinigte_daten


# ====================================================================
# FUNKTION 3: Zeitliche Merkmale hinzufügen
# ====================================================================
def zeitliche_merkmale_hinzufuegen(daten):
    """Fügt Jahr, Monat, Wochentag und Stunde hinzu"""
    daten_mit_zeit = daten.copy()
    daten_mit_zeit['Jahr'] = daten_mit_zeit['InvoiceDate'].dt.year
    daten_mit_zeit['Monat'] = daten_mit_zeit['InvoiceDate'].dt.month
    daten_mit_zeit['Wochentag'] = daten_mit_zeit['InvoiceDate'].dt.dayofweek
    daten_mit_zeit['Stunde'] = daten_mit_zeit['InvoiceDate'].dt.hour
    print("[OK] Zeitliche Merkmale hinzugefügt")
    return daten_mit_zeit

# ====================================================================
# KLASSE: Kundenloyalität analysieren
# ====================================================================
class KundenLoyalitaet:
    """Analysiert Kundenloyalität basierend auf Bestellhäufigkeit"""

    def __init__(self, daten):
        self.daten = daten
        self.loyalitaet_tabelle = None

    # Geringere Recency = aktiverer Kunde
    def recency_berechnen(self, gruppe):
        """Berechnet Recency: Tage seit letztem Kauf"""
        referenz_datum = self.daten['InvoiceDate'].max() + pd.Timedelta(days=1)
        letzter_kauf = gruppe['InvoiceDate'].max()
        tage_seit_kauf = (referenz_datum - letzter_kauf).days
        return tage_seit_kauf

    # Höher Frequency = treuerer Kunde
    @staticmethod
    def frequency_berechnen(gruppe):
        """Berechnet Frequency: Anzahl eindeutiger Bestellungen"""
        return gruppe['InvoiceNo'].nunique()

    # Höher Monetary = wertvollerer Kunde
    @staticmethod
    def monetary_berechnen(gruppe):
        """Berechnet Monetary: Geldwert-Gesamtumsatz vom kunden"""
        return gruppe['TotalPrice'].sum()

    def analysiere(self):
        """Führt komplette Loyalitätsanalyse durch"""
        # RFM für jeden Kunden berechnen
        kunden_gruppen = self.daten.groupby('CustomerID')

        rfm_liste = []  # Liste von dictionaries: bessere lesbarkeit - einfach umwandelung in Dataframe
        for kunden_id, gruppe in kunden_gruppen:
            recency = self.recency_berechnen(gruppe)
            frequency = self.frequency_berechnen(gruppe)
            monetary = self.monetary_berechnen(gruppe)

            rfm_liste.append({
                'CustomerID': kunden_id,
                'Recency': recency,
                'Frequency': frequency,
                'Monetary': monetary
            })

        # Tabelle erstellen mit DataFrame
        self.loyalitaet_tabelle = pd.DataFrame(rfm_liste)

        # Loyalitätssegment mit Quantile zuweisen in 3 Teil
        q33 = self.loyalitaet_tabelle['Frequency'].quantile(0.33)
        q66 = self.loyalitaet_tabelle['Frequency'].quantile(0.66)

        # Segment-Label zuweisen
        segmente = []
        for freq in self.loyalitaet_tabelle['Frequency']:

            if freq <= q33:
                segmente.append('Bronze')
            elif freq <= q66:
                segmente.append('Silver')
            else:
                segmente.append('Gold')

        self.loyalitaet_tabelle['Loyalitaet'] = segmente

        # Loyalitaet als Categorical mit fester Reihenfolge definieren
        self.loyalitaet_tabelle['Loyalitaet'] = pd.Categorical(
            self.loyalitaet_tabelle['Loyalitaet'],
            categories=['Bronze', 'Silver', 'Gold'],
            ordered=True
        )

        # Nach Frequency Sortieren (loyalste Kunden zuerst)
        self.loyalitaet_tabelle = self.loyalitaet_tabelle.sort_values(
            by='Frequency',
            ascending=False
        ).reset_index(drop=True)

        print("[OK] Kundenloyalität analysiert")
        print(f"   - Gold-Kunden: {(self.loyalitaet_tabelle['Loyalitaet'] == 'Gold').sum()}")
        print(f"   - Silver-Kunden: {(self.loyalitaet_tabelle['Loyalitaet'] == 'Silver').sum()}")
        print(f"   - Bronze-Kunden: {(self.loyalitaet_tabelle['Loyalitaet'] == 'Bronze').sum()}")

        return self.loyalitaet_tabelle

# ====================================================================
# FUNKTION 4: Zeitliche Kaufmuster analysieren
# ====================================================================
def kaufmuster_zeitlich_analysieren(daten):
    """
    Analysiert zeitliche Kaufmuster:
    - Nach Stunden des Tages
    - Nach Monaten des Jahres
    """
    print("\n" + "=" * 60)
    print("ZEITLICHE KAUFMUSTER")
    print("=" * 60)

    # Nach Stunden
    bestellungen_pro_stunde = daten.groupby('Stunde')['InvoiceNo'].nunique()  #Pandas erstellt automtisch eine Series
    beste_stunde = bestellungen_pro_stunde.idxmax()
    print(f"[*] Beste Verkaufsstunde: {beste_stunde}:00 Uhr ({bestellungen_pro_stunde.max()} Bestellungen)")

    # Nach Monaten
    bestellungen_pro_monat = daten.groupby('Monat')['InvoiceNo'].nunique()  #Pandas erstellt automtisch eine Series
    bester_monat = bestellungen_pro_monat.idxmax()
    monatsnamen = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
    print(f"[*] Bester Verkaufsmonat: {monatsnamen[bester_monat - 1]} ({bestellungen_pro_monat.max()} Bestellungen)")
    print("=" * 60)

    return bestellungen_pro_stunde, bestellungen_pro_monat

# ====================================================================
# FUNKTION 5: Top-Produkte analysieren
# ====================================================================
def top_produkte_analysieren(daten, anzahl=10):
    """Findet die meistverkauften Produkte"""
    print("\n" + "=" * 60)
    print("TOP-PRODUKTE")
    print("=" * 60)

    top_produkte = daten.groupby('Description')['Quantity'].sum().nlargest(anzahl) #Pandas erstellt automtisch eine Series

    rang = 1
    for produkt, menge in top_produkte.items():  # Produktname kürzen wenn zu lang

        produkt_kurz = produkt[:40] + "..." if len(produkt) > 40 else produkt
        print(f"{rang}. {produkt_kurz}: {int(menge)} Stück")
        rang += 1

    print("=" * 60)
    return top_produkte
# ====================================================================
# FUNKTION 6: Visualisierung - Kundenloyalität
# ====================================================================
def plot_kundenloyalitaet(loyalitaet_daten):
    """Erstellt 4 Plots zur Kundenloyalität"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Kundenloyalität Analyse', fontsize=16, fontweight='bold')

    # Feste Reihenfolge und Farben definieren
    plot_reihenfolge = ['Bronze', 'Silver', 'Gold']
    farben_dict = {'Bronze': '#CD7F32', 'Silver': '#C0C0C0', 'Gold': '#FFD700'}

    # Plot 1: Verteilung der Kaufhäufigkeit
    axes[0, 0].hist(loyalitaet_daten['Frequency'], bins=30, color='skyblue', edgecolor='black')
    axes[0, 0].set_title('Verteilung: Kaufhäufigkeit')
    axes[0, 0].set_xlabel('Anzahl Bestellungen')
    axes[0, 0].set_ylabel('Anzahl Kunden')
    axes[0, 0].grid(alpha=0.3) # 30 % Transparenz

    # Plot 2: Loyalitätssegmente (Bronze, Silver, Gold)
    segment_anzahl_liste = []    # speicheren die Anzahl der Kunden in jedem Segment
    farben_liste = []            # speicheren der Farben für jedes Segment
    for segment in plot_reihenfolge:
        anzahl = (loyalitaet_daten['Loyalitaet'] == segment).sum() # Auswahl der spalte "Loyalität" aus dem DataFrame
        segment_anzahl_liste.append(anzahl)                       # hinzufügen die Kundenzahl zur Liste(Höhe der Balken)
        farben_liste.append(farben_dict[segment])

    axes[0, 1].bar(range(len(plot_reihenfolge)), segment_anzahl_liste, color=farben_liste, edgecolor='black')
    axes[0, 1].set_title('Loyalitätssegmente')
    axes[0, 1].set_xticks(range(len(plot_reihenfolge)))     # 0,1,2 für x
    axes[0, 1].set_xticklabels(plot_reihenfolge)
    axes[0, 1].set_ylabel('Anzahl Kunden')
    axes[0, 1].grid(alpha=0.3)

    # Plot 3: Umsatz nach Segment (Bronze, Silver, Gold)
    umsatz_liste = []    # zum Speichern des Umsatzes jedes Segments
    farben_liste2 = []
    for segment in plot_reihenfolge:
        umsatz = loyalitaet_daten[loyalitaet_daten['Loyalitaet'] == segment]['Monetary'].sum() # Gesamtumsatz für ein Segment
        umsatz_liste.append(umsatz)
        farben_liste2.append(farben_dict[segment])

    axes[1, 0].bar(range(len(plot_reihenfolge)), umsatz_liste, color=farben_liste2, edgecolor='black')
    axes[1, 0].set_title('Gesamtumsatz pro Segment')
    axes[1, 0].set_xticks(range(len(plot_reihenfolge)))
    axes[1, 0].set_xticklabels(plot_reihenfolge)
    axes[1, 0].set_ylabel('Umsatz')
    axes[1, 0].grid(alpha=0.3)

    # Plot 4: Umsatzverteilung
    axes[1, 1].hist(loyalitaet_daten['Monetary'], bins=30, color='lightcoral', edgecolor='black')
    axes[1, 1].set_title('Verteilung: Kundenumsatz')
    axes[1, 1].set_xlabel('Umsatz pro Kunde')
    axes[1, 1].set_ylabel('Anzahl Kunden')
    axes[1, 1].grid(alpha=0.3)
    plt.tight_layout()
    plt.show()

# ====================================================================
# FUNKTION 7: Visualisierung - Zeitliche Muster
# ====================================================================
def plot_zeitliche_muster(daten, stunden_daten, monats_daten, top_produkte):
    """Erstellt 4 Plots zu zeitlichen Mustern"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Zeitliche Kaufmuster & Produkte', fontsize=16, fontweight='bold')

    # Plot 1: Bestellungen nach Wochentag
    wochentag_namen = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']
    wochentag_daten = daten.groupby('Wochentag')['InvoiceNo'].nunique()

    axes[0, 0].bar([wochentag_namen[i] for i in wochentag_daten.index],
                   wochentag_daten.values, color='orange', edgecolor='black')
    axes[0, 0].set_title('Bestellungen nach Wochentag')
    axes[0, 0].set_ylabel('Anzahl Bestellungen')
    axes[0, 0].grid(alpha=0.3)

    # Plot 2: Bestellungen nach Monat
    monatsnamen = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
    monat_labels = [monatsnamen[i - 1] for i in monats_daten.index]

    axes[0, 1].plot(monat_labels, monats_daten.values, marker='o',
                    color='blue', linewidth=2, markersize=8)
    axes[0, 1].set_title('Bestellungen nach Monat')
    axes[0, 1].set_ylabel('Anzahl Bestellungen')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(alpha=0.3)

    # Plot 3: Bestellungen nach Tageszeit
    axes[1, 0].plot(stunden_daten.index, stunden_daten.values,
                    marker='o', color='green', linewidth=2, markersize=6)
    axes[1, 0].set_title('Bestellungen nach Tageszeit')
    axes[1, 0].set_xlabel('Stunde')
    axes[1, 0].set_ylabel('Anzahl Bestellungen')
    axes[1, 0].set_xticks(range(0, 24, 2))
    axes[1, 0].grid(alpha=0.3)

    # Plot 4: Top 10 Produkte

    produkt_namen = [p[:30] + "..." if len(p) > 30 else p for p in top_produkte.index]
    axes[1, 1].barh(range(len(top_produkte)), top_produkte.values, color='purple', edgecolor='black')
    axes[1, 1].set_yticks(range(len(top_produkte)))
    axes[1, 1].set_yticklabels(produkt_namen, fontsize=8)
    axes[1, 1].set_title('Top 10 Produkte')
    axes[1, 1].set_xlabel('Verkaufte Menge')
    axes[1, 1].invert_yaxis()
    axes[1, 1].grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


# ====================================================================
# HAUPTPROGRAMM
# ====================================================================
if __name__ == "__main__":       # Code wird ausgeführt, wenn die Datei direkt ausgeführt wird
    # Schritt 1: Daten laden
    df = datei_laden('online_sales_data.csv')

    # Schritt 2: Daten bereinigen
    df = daten_saeubern(df)

    # Schritt 3: Zeitliche Features hinzufügen
    df = zeitliche_merkmale_hinzufuegen(df)

    # Schritt 4: Kundenloyalität analysieren
    loyalitaet_analyse = KundenLoyalitaet(df)
    loyalitaet_tabelle = loyalitaet_analyse.analysiere()

    # Schritt 5: Zeitliche Kaufmuster
    stunden_muster, monats_muster = kaufmuster_zeitlich_analysieren(df)

    # Schritt 6: Top-Produkte
    top_10_produkte = top_produkte_analysieren(df, anzahl=10)

    # Schritt 7: Statistische Zusammenfassung
    print("\n" + "=" * 60)
    print("STATISTISCHE ZUSAMMENFASSUNG")
    print("=" * 60)
    print(f"Gesamtanzahl Kunden: {len(loyalitaet_tabelle)}")
    print(f"Durchschnittliche Bestellungen pro Kunde: {loyalitaet_tabelle['Frequency'].mean():.2f}")
    print(f"Gesamtumsatz: {df['TotalPrice'].sum():.2f}")
    print(f"Durchschnittlicher Umsatz pro Kunde: {loyalitaet_tabelle['Monetary'].mean():.2f}")
    print("=" * 60)

    # Schritt 8: Loyalitätstabelle anzeigen (Top 20)
    print("\n" + "=" * 60)
    print("TOP 20 LOYALSTE KUNDEN")
    print("=" * 60)
    print(loyalitaet_tabelle.head(20).to_string(index=False))
    print("=" * 60)

    # Schritt 9: Statistik nach Segment
    print("\n" + "=" * 60)
    print("STATISTIK NACH LOYALITÄTSSEGMENT")
    print("=" * 60)
    reihenfolge = ['Bronze', 'Silver', 'Gold']
    segment_stats = loyalitaet_tabelle.groupby('Loyalitaet', observed=True).agg({
        'CustomerID': 'count',
        'Frequency': 'mean',
        'Monetary': ['mean', 'sum']
    }).round(2)
    segment_stats = segment_stats.reindex(reihenfolge, fill_value=0) # Neuordnung der Zeilen basierend auf der Liste reihenfolge
    segment_stats.columns = ['Anzahl Kunden', 'Durchschn. Bestellungen',
                             'Durchschn. Umsatz', 'Gesamt Umsatz']
    print(segment_stats.to_string())
    print("=" * 60)
    print("\n[OK] Analyse abgeschlossen!")

    # Schritt 10: Visualisierungen
    plot_kundenloyalitaet(loyalitaet_tabelle)
    plot_zeitliche_muster(df, stunden_muster, monats_muster, top_10_produkte)
