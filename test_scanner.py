import importlib.util
from pathlib import Path
from unittest.mock import patch
import pytest

spec = importlib.util.spec_from_file_location("scanner", Path(__file__).parent / "cisa-key-scanner.py")
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)

FAKE_DATA = [
    {"cveID": "CVE-2026-0001", "dateAdded": "2026-01-01", "vendorProject": "Microsoft", "product": "Windows"},
    {"cveID": "CVE-2026-0002", "dateAdded": "2026-12-01", "vendorProject": "Microsoft", "product": "Office"},
    {"cveID": "CVE-2026-0003", "dateAdded": "2026-06-01", "vendorProject": "Cisco", "product": "ASA"},
]

def test_tvatta_filnamn():
    assert scanner.tvatta_filnamn("Windows 11 / Server") == "Windows_11_Server"
    assert scanner.tvatta_filnamn("../../hemlig") == "hemlig"
    assert scanner.tvatta_filnamn("???") == "sokning"

def test_ogiltig_indata_ger_exit_2(monkeypatch):
    monkeypatch.setattr("sys.argv", ["cisa-key-scanner.py", "-s", "Microsoft", "-l", "0"])
    with pytest.raises(SystemExit) as e:
        scanner.main()
    assert e.value.code == 2


def test_tom_sokning_ger_exit_0(monkeypatch):
    monkeypatch.setattr("sys.argv", ["cisa-key-scanner.py", "-s", "OkandProdukt123"])
    with patch.object(scanner, "hamta_sarbarheter", return_value=FAKE_DATA):
        with pytest.raises(SystemExit) as e:
            scanner.main()
        assert e.value.code == 0


def test_filtrering_och_sortering_skapar_rapport(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["cisa-key-scanner.py", "-s", "Microsoft", "-l", "1"])
    with patch.object(scanner, "hamta_sarbarheter", return_value=FAKE_DATA):
        with pytest.raises(SystemExit) as e:
            scanner.main()
        assert e.value.code == 0

    rapport = tmp_path / "rapport_microsoft.txt"
    assert rapport.exists()
    innehall = rapport.read_text(encoding="utf-8")
    assert "CVE-2026-0002" in innehall  
    assert "CVE-2026-0001" not in innehall