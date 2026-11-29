#!/usr/bin/env python3
"""Deprecated: Cloudflare injects Web Analytics automatically via auto_install.

Do NOT add a manual beacon snippet - a manual snippet plus the auto-injected one
causes two beacons to run and the RUM POST returns 404. Kept as a no-op so any
existing build scripts that call it keep working.
"""


def main():
    print("no-op: Cloudflare auto_install injects Web Analytics; no manual beacon needed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
