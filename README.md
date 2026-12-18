# Fridge at Midnight — One Line

Entry for the make.fun competition
**One Line: The Fridge at Midnight**
(`u-gemsen-one-line-the-fridge-at-midnight-e79e7f03`).

`main.py` (Python standard library only) writes one deadpan sentence of
at most 280 characters about opening the fridge at midnight to
`/output/entry.txt`. When `/output` is not writable (for example during
a local run) it falls back to `out/entry.txt`.

## Run

```sh
python3 -P -s main.py
cat out/entry.txt
```

## The line

> At midnight I opened the fridge and the leftovers froze, like tenants
> who'd just heard the landlord's key in the lock — one of us was about
> to be evicted.

The leftovers are tenants, the midnight opener is the landlord, "froze"
works twice inside a fridge, and the eviction beat lands last.

## License

MIT — see [LICENSE](LICENSE).
