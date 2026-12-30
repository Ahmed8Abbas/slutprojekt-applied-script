# CISA KEV Vulnerability Scanner

Ett kommandoradsverktyg (CLI) i Python som hämtar, filtrerar och exporterar de mest aktuella aktivt utnyttjade sårbarheterna från CISA:s officiella Known Exploited Vulnerabilities (KEV)-katalog.

## Syfte och funktioner
Verktyget är byggt för att snabbt ge IT- och säkerhetspersonal en överblick över de senaste kritiska sårbarheterna för en specifik leverantör eller produkt (t.ex. Microsoft eller Cisco) och spara resultatet i en läsbar textrapport.
- **Miljökontroll:** Verifierar Python 3.8+, `requests`-biblioteket och skrivrättigheter före körning.
- **Sökning och sortering:** Filtrerar på produkt eller leverantör och sorterar de senaste träffarna efter datum.
- **Säker rapportexport:** Tvättar filnamnet med regex (`tvatta_filnamn`) för att förhindra ogiltiga tecken och sparar rapporten till en `.txt`-fil.

## Flödesschema
```mermaid
flowchart TD
    A[Start] --> B[Läs in CLI-flaggor eller fråga efter sökord]
    B -->    C{Miljö OK? Python 3.8+, requests & skrivrättigheter}
    C -- Nej --> C1[Skriv felmeddelande & avsluta exit 1]
    C -- Ja --> D{Giltig indata?}
    D -- Nej --> E[Skriv felmeddelande & avsluta exit 2]
    D -- Ja --> F[Hämta KEV JSON-data från CISA]
    F --> G[Filtrera på sökord & sortera nyast först]
    G --> H{Träffar > 0?}
    H -- Nej --> I[Meddela inga träffar & avsluta exit 0]
    H -- Ja --> J[Tvätta filnamn & spara rapport till .txt]
    J --> K[Skriv ut i terminal & avsluta exit 0]
```

## Installation och användning

1. Klona repot och gå in i mappen:
   ```bash
   git clone https://github.com
   cd slutprojekt-applied-script
   ```
2. Installera beroendet `requests`:
   ```bash
   pip install requests
   ```
3. Kör skriptet:
   ```bash
   python cisa-key-scanner.py -s Cisco -l 3
   ```

## CLI-flaggor

| Flagga | Lång flagga | Beskrivning | Standard |
| :--- | :--- | :--- | :--- |
| `-s` | `--search` | Produktnamn eller leverantör att söka efter | Frågar interaktivt |
| `-l` | `--limit` | Antal aktuella sårbarheter att visa och spara | `3` |
| `-v` | `--version` | Visar skriptets versionsnummer och avslutar | `1.0.0` |
| `-h` | `--help` | Visar hjälptext och flaggor | - |

## Exit-koder
- `0` – Skriptet kördes utan fel (eller inga träffar hittades).
- `1` – Miljö-, nätverks-, data- eller filfel (t.ex. saknat `requests`-bibliotek eller timeout mot CISA).
- `2` – Felaktig användarindata (t.ex. tomt sökord eller `--limit` mindre än 1).

> **Tips:** Utan `-l` / `--limit` visas de **3** nyaste sårbarheterna. Det finns ingen maxgräns, anger du ett större tal än antalet träffar visas helt enkelt alla. Skriver du t.ex. `-s Cisco -l` kommer skriptet att ge `sys.exit(2)` eftersom det förväntar sig ett positivt heltal (1 eller mer). Dessutom söker skriptet efter en produkt eller leverantör åt gången (söker du på t.ex. `"Microsoft Cisco"` letar den efter exakt den frasen och ger `0` träffar).

## Köra tester (pytest)
1. Installera `pytest`:
   ```bash
   pip install pytest
   ```
2. Kör testsviten (utan krav på internetuppkoppling):
   ```bash
   pytest
   ```

## Exempel på körning
![Exempel på terminalutskrift vid sökning på Cisco](screenshot.png)
