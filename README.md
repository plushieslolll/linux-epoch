# linux-epoch

Convert Unix timestamps in seconds or milliseconds to UTC and back.

Pass an integer or ISO timestamp with Z or an offset. Use --ms for milliseconds in either direction. Fractional units round down.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-epoch.py 1700000000000 --ms
```

```text
2023-11-14T22:13:20+00:00
```

## Test

Run `python3 test_cli.py` to check the command line examples.
