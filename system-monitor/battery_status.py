#!/usr/bin/env python3
"""One-click: battery charge and health status."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    battery = psutil.sensors_battery()
    if battery is None:
        print('No battery detected (desktop PC?).')
        return
    state = 'charging' if battery.power_plugged else 'on battery'
    print(f'Battery: {battery.percent:.0f}%  ({state})')
    secs_left = battery.secsleft
    if isinstance(secs_left, int) and secs_left > 0:
        hours, minutes = secs_left // 3600, secs_left % 3600 // 60
        print(f'Time remaining: {hours}h {minutes}m')
    if battery.percent < 20 and not battery.power_plugged:
        print('\nLow battery - plug in!')


if __name__ == '__main__':
    main()
