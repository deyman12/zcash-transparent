import sys
sys.path.insert(0, "src")
from zcash_transparent.zcash import (sapling_hierarchy,
                                     transparent_address)


def test_zcash():
    assert transparent_address(1).startswith("t1")
    hierarchy = sapling_hierarchy(bytes(32))
    assert hierarchy


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
