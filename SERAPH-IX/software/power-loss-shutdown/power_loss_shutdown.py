#!/usr/bin/env python3
"""Shut SERAPH-IX down cleanly when main power stays off too long.

GPIO 26 senses the 5 V step-down output through a divider:
5 V -> 10 kOhm -> GPIO 26 -> 20 kOhm -> GND.
High means main power is present. Low means the UPS board is carrying the load.
"""
import argparse
import subprocess
import time

X735_OFF = ["/usr/local/bin/xSoft.sh", "0", "20"]  # what the x735off alias runs


def wait_for_long_outage(power_present, limit_s, poll_s=5,
                         clock=time.monotonic, sleep=time.sleep, log=print):
    """Return once power has been missing for limit_s without a break."""
    lost_at = None
    while True:
        if power_present():
            if lost_at is not None:
                log("Main power is back.")
            lost_at = None
        elif lost_at is None:
            lost_at = clock()
            log(f"Main power lost. Shutdown in {limit_s / 60:.0f} min unless it returns.")
        elif clock() - lost_at >= limit_s:
            return
        sleep(poll_s)


def shut_down(run=subprocess.run, sleep=time.sleep, log=print):
    log("Outage limit reached. Shutting down.")
    try:
        run(X735_OFF, check=True)
        sleep(60)  # the X735 service normally powers the Pi off within this time
        log("Still running after the X735 request.")
    except (OSError, subprocess.CalledProcessError) as err:
        log(f"X735 shutdown failed: {err}")
    # Protects the SD card, but leaves the X735 powered.
    run(["systemctl", "poweroff"], check=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minutes", type=float, default=45, help="outage limit (default: 45)")
    parser.add_argument("--pin", type=int, default=26, help="sense GPIO (default: 26)")
    args = parser.parse_args()

    from gpiozero import DigitalInputDevice
    # The internal pull-down makes a broken sense wire read as "power lost".
    sense = DigitalInputDevice(args.pin, pull_up=False)
    wait_for_long_outage(lambda: bool(sense.value), args.minutes * 60)
    shut_down()


if __name__ == "__main__":
    main()
