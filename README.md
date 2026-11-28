# ripgrep

Ripgrep, compiled and packaged for Sailfish OS.

ripgrep source code: https://github.com/BurntSushi/ripgrep

Please see [the original ripgrep README.md](https://github.com/BurntSushi/ripgrep/blob/master/README.md) for more info.

How to build:

```bash
git clone git@github.com:direc85/ripgrep.git
cd ripgrep/ripgrep
cargo vendor > .cargo/config.toml
cd ..
sfdk build
```
