# Git Dragon

A flying Western pixel dragon for [Logan's GitHub profile](https://github.com/loganhutcheson), adapted from [git-koi](https://github.com/yalongwastaken/git-koi).

## How it works

1. The fork's GitHub Action (`action.yml`) downloads the upstream `git-koi` 1.0.2 collector (with checksum verification) to snapshot public GitHub activity using the built-in `GITHUB_TOKEN`.
2. [`scripts/dragon.py`](scripts/dragon.py) renders `dragon.gif` and `dragon.png` over a moonlit mountain scene with shooting stars:
   - **Lifetime contributions** grow the dragon.
   - **Last 7 days of activity** drive wingbeat speed and color the wings, scales, and glowing tail.

## Render locally

```sh
python -m pip install Pillow==12.2.0
python scripts/dragon.py snapshot.json --output-dir dragon
```

## Repository layout

- `scripts/dragon.py` — transparent looping GIF/PNG dragon renderer
- `action.yml` — GitHub Action combining the upstream collector and dragon renderer
- `src/`, `tests/`, `docs/` — upstream Rust collector library and documentation from `git-koi`

## Attribution & license

Forked from [yalongwastaken/git-koi](https://github.com/yalongwastaken/git-koi) by Anthony Yalong. Licensed under the [MIT License](LICENSE).
