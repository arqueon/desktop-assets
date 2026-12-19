# Dux and Matugen themes

Use these files to reproduce an application theme on another machine. Each template contains color tokens, so the result follows the palette of the desktop where it runs. The catalogue includes no user profiles, credentials or rendered wallpapers.

## Start with the application

| Application | What to use | How it takes effect |
| --- | --- | --- |
| [Zed](zed/README.md) | Dux's [native template](dux/templates/dank-zed.json) and the [Zed selection](zed/settings.fragment.json) | Enable Zed in Dux, then select the light and dark variants in Zed. |
| [Trilium](trilium/README.md) | Next-based CSS and an optional Python helper | After explicit setup, ETAPI updates a theme note for this device. Choose the theme once in each client. |
| [Herdr](herdr/README.md) | TUI theme block and desktop JSON | Merge the TUI block with your own settings before enabling the reload hook. Choose **matugen** in Herdr App. |
| [Fuzzel](fuzzel/README.md) | Color include | Next launch |
| [Plannotator](plannotator/README.md) | CSS and optional Bun preload | Review pages opened through the wrapper follow changes. |
| [Quarto](quarto/README.md) | Automatic, light and dark SCSS | Next HTML or Reveal.js render |
| [Strata](strata/README.md) | TOML theme | Choose Matugen once. Strata watches its theme directory. |
| [Orca](orca/README.md) | App and terminal JSON templates | Install the separate Orca plugin for integration and reload. |
| [Zotero](zotero/README.md) | Installation guide | The separate add-on supplies the runtime integration. |

## Install or use the checkout

Use the files here directly, or run `makepkg -si` in this directory on Arch or CachyOS. The repository installer includes the same package with `--dms` and `--all`. The package places this catalogue under `/usr/share/desktop-assets/matugen/`. It never edits your home directory, registers hooks or starts applications. Remove the package with `sudo pacman -R arqueon-desktop-matugen` after removing any references to that directory from your own configuration.

For a template Dux already provides, enable **Run DMS templates** and turn on the corresponding app in Dux settings. The [native templates](dux/templates/) and [config fragments](dux/configs/) mirror version 2.2.0 for reference, including terminal emulators, editors, GTK, Qt, browsers, chat clients and compositors. Dux resolves paths such as `SHELL_DIR` and `CONFIG_DIR`. Registering the same output again in your user configuration creates two writers.

For a companion template, follow its guide and enable **Run user templates** in Dux. Add only the sections you need to your existing `~/.config/matugen/config.toml`. If a target is already managed by your dotfiles, update that source. Matugen replaces its output file on each run. Keep unrelated settings in your source template or a separate include. Review any hook before enabling it. The Trilium helper can write notes once you configure credentials.

Change the palette and check the application's output file and appearance. If the output file changes but the application does not, check its theme selection and reload behavior in the table above. Dux supplies additional palette data such as `dank16` and `dank16term` that standalone Matugen runs may lack.

## Sources and verification

- [Dux Shell 2.2.0](https://github.com/duxlabs-dev/dux-shell/tree/83d492c64041e891cecec09d661da70e71d00f93/quickshell/matugen) supplies the contents of `dux/` under the [MIT license](licenses/dux-shell.MIT). The native Zed template credits Adarsh219.
- [Dux Theme Sync](https://github.com/arqueon/dms-theme-sync/tree/103435841c4cfd76a94dfd37960f1a8e7c919faf/assets) supplies the companion guides, helpers and templates under [GPL-3.0-or-later](licenses/dms-theme-sync.GPL-3.0), with the [Strata Extras MIT notice](licenses/strata-extras.MIT) for its template. The Trilium helper checks the current Dux cache first.
- [Orca Dux Matugen](https://github.com/arqueon/orca-dux-matugen/tree/d8079fa0f4f2033192dbc48caad2169a5fad6fac/matugen) supplies the two Orca templates under the [MIT license](licenses/orca-dux-matugen.MIT).

Run `python3 tests/test-matugen.py` from the repository root with Python 3.11+ and Matugen 4.2. It renders the 12 application templates in both modes with synthetic terminal colors and validates the outputs. It runs no application hooks. The package also checks its file manifest before installation.
