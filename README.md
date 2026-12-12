# Zcash Transparent

Zcash transparent (t1/t3) address derivation and the Sapling spending-key hierarchy: ask, nsk, ovk, and the incoming viewing key components.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/zcash-transparent.git
```

## Usage

```bash
zcash-transparent address
zcash-transparent p2sh <redeem-script-hex>
zcash-transparent sapling
```

## Notes

- Transparent addresses are Bitcoin P2PKH/P2SH with two-byte Zcash prefixes.
- The Sapling hierarchy shown is the key-derivation structure; shielded address encoding needs the full Sapling circuit parameters and is out of scope.

## License

MIT
