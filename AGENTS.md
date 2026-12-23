# AI Agent Instructions (`AGENTS.md`)

Detta dokument definierar riktlinjer och arbetsregler för AI-agenter (t.ex. GitHub Copilot, Claude Code eller LLM-assistenter) som bidrar till projektet **CISA KEV Vulnerability Scanner**.

## Kodstandard och arkitektur
- **Språk:** Python 3.8 eller nyare. All kod ska följa PEP 8 och använda tydliga typannoteringar (`typing`).
- **Beroenden:** Håll externa beroenden till ett minimum (endast `requests` utöver Pythons standardbibliotek).
- **Felhantering:** Använd alltid tydliga felmeddelanden till `sys.stderr` och returnera korrekta exit-koder (`0` vid framgång, `1` vid miljö-/nätverks-/filfel, `2` vid felaktig användarindata).

## Säkerhetsregler
- **Indatavalidering:** Alla sökord som används för att skapa filnamn måste tvättas via `tvatta_filnamn()` med regex för att förhindra ogiltiga tecken och Path Traversal.
- **Nätverksanrop:** Alla HTTP-anrop mot CISA ska ha en uttrycklig timeout (standard: 15 sekunder) och hantera nätverks- samt JSON-fel utan okontrollerade krascher.
- **Inga hårdkodade hemligheter:** Lämna aldrig API-nycklar, lösenord eller personuppgifter i koden eller i exempelfiler.

## Arbetsflöde och Pull Requests
- Arbeta alltid i separata feature- eller docs-brancher – pusha aldrig direkt till `main`.
- Varje Pull Request måste innehålla: vem som skapade den, hur AI använts, syftet med ändringen samt vilka tester som genomförts.
