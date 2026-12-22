import argparse
import os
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

def main() -> None:
    verifiera_miljo()
    args = parse_argument()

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
    print(f"Miljö och indata OK! Redo att söka efter '{sokord}' (max {args.limit} träffar).")
    sys.exit(0)

if __name__ == "__main__":
    main()