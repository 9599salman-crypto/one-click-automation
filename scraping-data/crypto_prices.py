#!/usr/bin/env python3
"""One-click: live crypto prices from CoinGecko (no API key needed)."""
import json
import sys
import urllib.request


def main():
    coins = input('Coins (comma separated, Enter = bitcoin,ethereum,solana): ').strip()
    coins = coins or 'bitcoin,ethereum,solana'
    currency = input('Currency (Enter = usd): ').strip().lower() or 'usd'
    url = (f'https://api.coingecko.com/api/v3/simple/price?ids={coins}'
           f'&vs_currencies={currency}&include_24hr_change=true')
    try:
        data = json.load(urllib.request.urlopen(url, timeout=15))
    except OSError:
        sys.exit('CoinGecko unreachable (rate limit? try again in a minute).')
    print()
    for coin, values in data.items():
        price = values.get(currency, 0)
        change = values.get(f'{currency}_24h_change', 0)
        arrow = '^' if change >= 0 else 'v'
        print(f'  {coin:<12} {price:>14,.4f} {currency.upper()}   '
              f'{arrow} {change:6.2f}% (24h)')


if __name__ == '__main__':
    main()
