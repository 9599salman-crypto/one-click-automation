#!/usr/bin/env python3
"""One-click: make a QR code guests can scan to join your Wi-Fi."""
import sys
from pathlib import Path

try:
    import qrcode
except ImportError:
    print('Needs qrcode:  pip install qrcode')
    sys.exit(1)


def main():
    ssid = input('Wi-Fi name (SSID): ').strip()
    if not ssid:
        sys.exit('No SSID given.')
    password = input('Password: ').strip()
    security = input('Security WPA/WEP/nopass (Enter = WPA): ').strip().upper() or 'WPA'
    payload = f'WIFI:T:{security};S:{ssid};P:{password};;'
    image = qrcode.make(payload)
    out = Path(f'wifi_{ssid}.png')
    image.save(out)
    print(f'Wi-Fi QR -> {out.resolve()}  (guests scan it with their camera)')


if __name__ == '__main__':
    main()
