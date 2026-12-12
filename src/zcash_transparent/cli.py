"""Zcash Transparent CLI."""
import argparse
import getpass
import hashlib
import json
import sys

from zcash_transparent.zcash import (sapling_hierarchy,
                                     transparent_address,
                                     transparent_p2sh)

def read_secret():
    return int(getpass.getpass(
        "Secret key (hex, hidden): "), 16)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="zcash-transparent")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("address")
    p = sub.add_parser("p2sh")
    p.add_argument("redeem_script_hex")
    sub.add_parser("sapling",
                   help="hierarchy from spending key")
    args = parser.parse_args(argv)
    if args.cmd == "address":
        print(transparent_address(read_secret()))
    elif args.cmd == "p2sh":
        print(transparent_p2sh(
            bytes.fromhex(args.redeem_script_hex)))
    else:
        key = bytes.fromhex(getpass.getpass(
            "Spending key (32 bytes hex, hidden): "))
        print(json.dumps(sapling_hierarchy(key),
                         indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
