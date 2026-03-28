import json
import socket
from pathlib import Path

_CONFIG_PATH = Path(__file__).resolve().parent / "printer_config.json"


def _load_printer_config():
    with open(_CONFIG_PATH, encoding="utf-8") as f:
        data = json.load(f)
    return str(data["host"]), int(data["port"])


def print_hello():
    # ^CI28 = interpret field data as UTF-8 (needed for å, ä, ö, etc.)
    zpl = (
        "^XA^CI28"
        "^FO50,80^A0N,80,80^FDVänersborg^FS"
        "^FO50,180^BY2,3,80^BCN,100,N,N,N^FDVänersborg^FS"
        "^XZ"
    )
    host, port = _load_printer_config()
    with socket.create_connection((host, port), timeout=5) as sock:
        sock.sendall(zpl.encode("utf-8"))

if __name__ == "__main__":
    print_hello()