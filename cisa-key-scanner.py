import argparse
import os
import re
from datetime import datetime
import sys

__version__ = "1.0.0"
CISA_KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

def verifiera_miljo(utdata_mapp: str = ".") -> None:
    if sys.version_info < (3, 8):
        print("Python 3.8 eller högre krävs.")
        sys.exit(1)


    try:
        import requests
    except ImportError:
        print("requests-biblioteket saknas. Installera det med 'pip install requests'.",
        file=sys.stderr,
    )
        sys.exit(1)

    if not os.access(utdata_mapp, os.W_OK):
        print(f"Miljöfel: Saknar skrivrättigheter i katalogen '{os.path.abspath(utdata_mapp)}'. Kontrollera behörigheter.",
        file=sys.stderr,
    )
        sys.exit(1)

def parse_argument() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sök efter de mest aktuella aktivt utnyttjade sårbarheterna i CISA:s KEV-katalog."
    )
    parser.add_argument(
        "-s",
        "--search",
        type=str,
        default=None,
        help="Produktnamn eller leverantör att söka efter (t.ex. 'Microsoft' eller 'Cisco')."
    )
    parser.add_argument(
        "-l",
        "--limit",
        type=int,
        default=3,
        help="Antal sårbarheter att visa (standard: 3)."
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
        help=f"Visa version (standard: %(prog)s {__version__})."
    )
    return parser.parse_args()

def hamta_sarbarheter(url: str) -> list:
     import requests
     try:
         svar = requests.get(url, timeout=15)
         svar.raise_for_status()
         return svar.json().get("vulnerabilities", [])
     except Exception as fel:
          print(f"Fel vid hämtning av sårbarheter: {fel}", file=sys.stderr)
          sys.exit(1)

def tvatta_filnamn(text:str) -> str:
    rensad = re.sub(r"[^a-zA-Z0-9_-]", "_", text)
    return re.sub(r"_+", "_", rensad).strip("_") or "sokning"

def main() -> None:
    args = parse_argument()
    verifiera_miljo()

    if args.limit < 1:
        print ("Fel: Begränsningen måste vara minst 1.", file=sys.stderr)
        sys.exit(2)

    if args.search is not None: 
            sokord = args.search.strip()

    else:
        try:
            sokord = input("Ange produktnamn eller leverantör att söka efter (t.ex. 'Microsoft' eller 'Cisco'): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAvslutar...")
            sys.exit(1)
    if not sokord:
            print("Fel: Sökordet kan inte vara tomt eller bara mellanslag.", file=sys.stderr)
            sys.exit(2)
    print(f"\nHämtar aktuell sårbarhetsdata från CISA för '{sokord}'...")
    sarbarheter = hamta_sarbarheter(CISA_KEV_URL)

    sokord_gemener =sokord.lower()
    traffar = [
         item
        for item in sarbarheter
        if sokord_gemener in item.get("product", "").lower()
        or sokord_gemener in item.get("vendorProject", "").lower()
    ]

    antal = len(traffar)
    if antal == 0:
        print(f"Inga aktivt utnyttjade sårbarheter hittades för '{sokord}'.")
        sys.exit(0)

    traffar_sorterade = sorted(traffar, key=lambda x: x.get("dateAdded", ""), reverse=True)
    aktuella = traffar_sorterade[: args.limit]

    saker_filnamn = f"rapport_{tvatta_filnamn(sokord_gemener)}.txt"

    print(f"Hittade {antal} träffar för '{sokord}'! (Visar de {len(aktuella)} mest aktuella)\n")

    try: 
        with open(saker_filnamn, "w", encoding="utf-8") as fil:
            fil.write(f"Sårbarhetsrapport för: {sokord.upper()} (De {len(aktuella)} mest aktuella)\n")
            fil.write(f"Totalt antal träffar i databasen: {antal}\n")
            fil.write(f"Skannad: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            fil.write("=" * 60 + "\n\n")

            for t in aktuella:
                rad = (
                    f"CVE: {t.get('cveID', 'N/A')} | Tillagd: {t.get('dateAdded', 'N/A')}\n"
                    f"Produkt: {t.get('vendorProject', 'N/A')} - {t.get('product', 'N/A')}\n"
                    f"Hot: {t.get('vulnerabilityName', 'N/A')}\n"
                    f"Åtgärd: {t.get('requiredAction', 'N/A')}\n"
                )
                print(rad)
                fil.write(rad + "\n")
    except OSError as fel:
        print(f"Filfel: Kunde inte skriva rapporten till '{saker_filnamn}' ({fel}).", file=sys.stderr)
        sys.exit(1)

    print(f"Klart! Rapporten har sparats i filen '{saker_filnamn}'.")
    sys.exit(0)


if __name__ == "__main__":
    main()