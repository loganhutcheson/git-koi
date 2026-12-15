# Git Dragon

The pixel dragon on [my GitHub profile](https://github.com/loganhutcheson), forked from [git-koi](https://github.com/yalongwastaken/git-koi). It grows with lifetime contributions; the last 7 days of activity set its wing speed and colors.

`action.yml` collects activity with the upstream git-koi tool, and [`scripts/dragon.py`](scripts/dragon.py) draws the GIF.

```sh
pip install Pillow==12.2.0
python scripts/dragon.py snapshot.json --output-dir dragon
```

Forked from [yalongwastaken/git-koi](https://github.com/yalongwastaken/git-koi) by Anthony Yalong. [MIT License](LICENSE).
