# Projektvision (`VISION.md`)

## Bakgrund och problemformulering
Varje vecka publiceras nya sårbarheter som aktivt utnyttjas av angripare i CISA:s Known Exploited Vulnerabilities (KEV)-katalog. För IT-administratörer och säkerhetsteam kan det vara tidskrävande att manuellt söka igenom webbgränssnitt för att se om ens egna leverantörer (t.ex. Microsoft eller Cisco) nyligen drabbats.

## Mål med verktyget
**CISA KEV Vulnerability Scanner** syftar till att erbjuda ett snabbt, lättviktigt och automatiserbart CLI-verktyg som på några sekunder hämtar de mest aktuella sårbarheterna för en vald leverantör och exporterar dem till en strukturerad textrapport.

## Framtida utveckling
- **Exportformat:** Stöd för att exportera rapporter även i JSON- och CSV-format via en `--format`-flagga.
- **Automatiserade varningar:** Mölighet att schemalägga skriptet och skicka notiser (t.ex. via webhook eller e-post) när nya sårbarheter läggs till för bevakade produkter.
- **Enhetstester:** Utöka projektet med automatiserade tester (`pytest`) som körs i CI/CD-flödet vid varje Pull Request.
