#!/usr/bin/env python3
"""
Скачивает конфиги из 5 удалённых TXT-файлов и сохраняет в папку data/.
Запускается из корня репозитория (например, из GitHub Actions).
"""

import os
import sys

try:
    import requests
except ImportError:
    print("Установите requests: pip install requests", file=sys.stderr)
    sys.exit(1)

# Маршрут (имя файла в data/) -> URL источника
SOURCES = {
    "free": "https://raw.githubusercontent.com/zenithdlcc-cmd/freevpnShieldWalker/refs/heads/main/freeserver.txt",
    "defaultrexdsubfsd32": "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/BLACK_VLESS_RUS_mobile.txt",
    "str032fngsub23fa": "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/BLACK_SS%2BAll_RUS.txt",
    "white34gfsliteeeew": "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/WHITE-SNI-RU-all.txt",
    "whitwfewefeliteee123": "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/WHITE-CIDR-RU-checked.txt",
}

DATA_DIR = "data"


def main():
    # Скрипт может запускаться из корня репо или из scripts/
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(repo_root, DATA_DIR)
    os.makedirs(data_path, exist_ok=True)

    session = requests.Session()
    session.headers.update({"User-Agent": "GitHub-Actions-Config-Fetcher/1.0"})

    for name, url in SOURCES.items():
        out_file = os.path.join(data_path, f"{name}.txt")
        try:
            r = session.get(url, timeout=30)
            r.raise_for_status()
            with open(out_file, "w", encoding="utf-8", newline="\n") as f:
                f.write(r.text)
            print(f"OK: {name}.txt")
        except Exception as e:
            print(f"ERROR {name}: {e}", file=sys.stderr)
            # Оставляем старый файл при ошибке, не перезаписываем
            if not os.path.exists(out_file):
                with open(out_file, "w", encoding="utf-8") as f:
                    f.write(f"# Ошибка загрузки: {e}\n")

    print("Done.")


if __name__ == "__main__":
    main()
