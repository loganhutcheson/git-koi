# Git dragon 🐉

A flying Western dragon for Logan’s GitHub profile, inspired by the rainbow dragon and blue fire in his dotfiles. Forked from [git-koi](https://github.com/yalongwastaken/git-koi).

The upstream collector reads public GitHub activity. `scripts/dragon.py` renders a transparent looping GIF: lifetime contributions grow the dragon, and contributions over the last seven days speed up its wingbeats. The seven-day contribution pattern colors the wings, scales and glowing tail. The dragon breathes blue fire over a moonlit mountain range with shooting stars.

The fork’s Action downloads the upstream 1.0.2 collector with checksum verification, then runs the Python renderer. Outputs are `dragon.gif` and `dragon.png`; `body` is retained for compatibility but does not affect the dragon. No extra token is required.

## Local rendering

```sh
python -m pip install Pillow==12.2.0
python scripts/dragon.py snapshot.json --output-dir dragon
```

Original project documentation follows.

---

# Git koi

Git koi draws a pixel-art koi from a GitHub account's public activity. Its
languages color it, its contributions grow it, its streaks mark it, and the day
that just ended decides how it swims. A nightly workflow puts the koi on a
profile README as a looping GIF, the same tool runs from the command line, and
the Rust library underneath is published on crates.io.

<p align="center">
  <img src="https://raw.githubusercontent.com/yalongwastaken/yalongwastaken/main/koi/koi.gif" width="256" alt="The author's koi, redrawn every night from the day's activity" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/bodies-dark.png" />
  <img src="docs/bodies-light.png" alt="The six bodies, white, black, Asagi, tea, gold, and platinum, at each growth stage" />
</picture>

## Repository Structure

```text
.
├── .github/      workflows, issue forms, and Dependabot
├── docs/         the getting-started guide and the render sheets
├── examples/     the profile workflow and the koi library generator
├── src/          the library and the git-koi command
├── tests/        the public-boundary tests and their fixtures
└── action.yml    the GitHub Action
```

## Usage

### Requirements

- For a koi on your profile README: a GitHub account. The Action runs in your
  profile repository's workflow with its built-in token.
- For the command line: a binary from the
  [releases page](https://github.com/yalongwastaken/git-koi/releases), or Rust
  at or above the `rust-version` in [Cargo.toml](Cargo.toml), plus the
  [GitHub CLI](https://cli.github.com), authenticated.
- For the library: Rust at or above that same version.

[docs/getting-started.md](docs/getting-started.md) walks through all three: the
Action in a profile workflow, the command line, and the library. The API is
documented on [docs.rs](https://docs.rs/git-koi).

## Author

**Anthony Yalong**

- Email: yalong.anthony123@gmail.com
- GitHub: [@yalongwastaken](https://github.com/yalongwastaken)

## License

MIT. See [LICENSE](LICENSE).
