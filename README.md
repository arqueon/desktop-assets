# desktop-assets

*Read this in [Spanish](README.es.md).*

Reproducible catalogue of icons, GTK/Qt themes, cursors and fonts for my
desktop (CachyOS + niri + Dux Desktop).

Everything resolves from **official repos or the AUR**. Nothing comes from a
personal repo or a manual build, so on a fresh machine this is enough:

### Base installation

```sh
git clone https://github.com/arqueon/desktop-assets
cd desktop-assets
less install.sh
bash install.sh             # base desktop
bash install.sh --all       # base + DMS integration + font pairings
```

The base includes Dux Icons. Use `--dms` to add the Matugen catalogue and the Catppuccin Kvantum/GTK
pair and `--fonts` for optional font pairings. Running the installer from a
checkout uses that branch's recipes.
The script works in a temporary directory and runs every
package transaction unattended (`--noconfirm`, no review or upgrade menus).
It authenticates `sudo` once at the start and keeps that credential alive; if
the timestamp is already active or passwordless sudo is configured, it needs
no input at all. Do not run it as root.

For Catppuccin GTK the installer deliberately builds the repository's fixed
recipe instead of the AUR PKGBUILD. Its `BATCH_MODE=true` skips the upstream
Vague/variant questions and prevents the build from trying to apply a theme to
the live session through `xfconf-query`.

The 28 Material Bibata variants are rendered during installation and occupy
about 550 MiB installed. This is a one-time build unless the pinned recipe is
updated.

The equivalent manual installation is:

```sh
git clone https://github.com/arqueon/desktop-assets
cd desktop-assets
paru -S --needed --asdeps --noconfirm --skipreview \
  dux-icons catppuccin-cursors-mocha gtk-engine-murrine \
  qadwaitadecorations-qt6 kvantum-theme-libadwaita-git qt6ct-kde
(cd recipes/material-bibata-cursor && makepkg -si --needed --noconfirm)
makepkg -si --needed --noconfirm
```

The first step exists because those six are the only hard *depends* that
live in the AUR; everything else comes from official repos and `pacman -U`
pulls it in by itself. (On CachyOS, `kvantum-theme-libadwaita-git` ships in
the `cachyos` repo and paru takes it from there without building.)

### Optional integrations

`qt6ct-kde`, `qt6-tools`, `xsettingsd`, `dconf`, Murrine, and all 28
`Bibata-Material-*` variants are now part of the base installation because they
complete the automatic synchronization routes in `dms-theme-sync`.

An additional optional visual pair is:

```sh
paru -S --needed --asdeps --noconfirm --skipreview kvantum-theme-catppuccin-git
(cd recipes/catppuccin-gtk-theme-git && makepkg -si --needed --noconfirm)
```

**`paru -U` does not work here** (verified 2026-07-10 with paru 2.1.0): it is a
*passthrough* to `pacman -U` and does not resolve AUR dependencies. Pre-install
the six AUR dependencies above, install the Bibata recipe, then use
`makepkg -si` or the explicit `pacman -U` command. The optional
`fonts-pairings` meta has its own recipe, so
it cannot block installation or upgrades of the base split package.

The base meta packages declare dependencies. Dux Desktop selects the theme and
Dux Theme Sync propagates it to applications.

### Dux and Matugen application themes

The [application catalogue](matugen/README.md) includes Trilium, Zed, both Herdr
interfaces, Fuzzel, Plannotator, Quarto, Strata, Orca and the native Dux 2.2
templates. Install just the catalogue with `(cd matugen && makepkg -si)`.
The `--dms` and `--all` options also install `arqueon-desktop-matugen` under
`/usr/share/desktop-assets/matugen/`. Select the applications you want from
the guide. Installation leaves your home directory and active hooks untouched.

In Dux 2.2 or later, choose **Dux Icons** under **Dux Theme Sync →
Icons & cursor**. Select it in both modes if you use separate light and
dark themes. Installation leaves your current selection unchanged.

## The catalogue

Packages marked with `*` come from the AUR; the rest, from official repos.

### What the meta always installs

`arqueon-desktop-assets` pulls in these eight, and each one its *depends*:

| Metapackage | Assets |
|---|---|
| `arqueon-desktop-engine` | `matugen` (Material You dynamic color) · `dconf` · `gsettings-desktop-schemas` · `xdg-desktop-portal-gtk` · `xsettingsd` |
| `arqueon-desktop-icons` | `dux-icons`\* (Dux generator; standalone through Dux 2.2.0, built into `/usr/bin/dms` on 2.2.1+) · `adwaita-icon-theme` and `breeze-icons` (mandatory GTK/Qt fallback) |
| `arqueon-desktop-themes` | `adw-gtk-theme` → `adw-gtk3` / `adw-gtk3-dark` · `breeze-gtk` (GTK half of the native Breeze pair) · `gtk-engine-murrine` (GTK2 themes) |
| `arqueon-desktop-unified` | `breeze` (Qt6) + `breeze5` (Qt5) · `kvantum` · `kvantum-theme-libadwaita-git`† (KvLibadwaita: libadwaita replicated in Qt) · `qadwaitadecorations-qt6`\* (Adwaita-style CSD for Qt windows) |
| `arqueon-desktop-qt` | `qt5ct` · `qt6ct-kde`\* · `qt6-tools` (`qtdiag` + `qtplugininfo`) |
| `arqueon-desktop-cursors` | `catppuccin-cursors-mocha`\* (all 16 accents, complete XCursor alias set) · `material-bibata-cursor` (local recipe, 28 variants for automatic accent matching) |
| `arqueon-desktop-fonts` | `otf-cascadia-code` · `ttf-jetbrains-mono` · `ttf-nerd-fonts-symbols` (glyphs via fallback) · `ttf-roboto` · `inter-font` · `adobe-source-serif-fonts` · `noto-fonts` + `-cjk` + `-emoji` (coverage) · `ttf-liberation` (MS metrics with a clean license) |
| `arqueon-desktop-login` | (empty: only documents SDDM/Plymouth optionals) |

† `cachyos` repo on CachyOS; AUR on plain Arch. Same for `otf-intel-one-mono`
among the optionals.

In total, the base install is 41 packages: the 9 metas (version-locked together) and 32 real
dependencies.

### The Qt + GTK pairs (why `unified` exists)

Qt only looks *the same* as GTK when both halves come from the same design
(research verified 2026-07-10):

| Pair | Qt half | GTK half | Status |
|---|---|---|---|
| **Breeze** | `breeze` (Qt6) + `breeze5` (Qt5), native QStyle | `breeze-gtk` | official repos and installed by the base metas; `dms-theme-sync` selects it only as a complete pair |
| **Libadwaita** (the home team) | `kvantum-theme-libadwaita-git`† | `adw-gtk-theme` | author on declared hiatus (Sep 2025); stable because the libadwaita look doesn't change |
| Qogir | `kvantum-theme-qogir-git`\* | `qogir-gtk-theme-git`\* | same author; separate light/dark and solid variants |
| Lavanda | `kvantum-theme-lavanda-git`\* | `lavanda-gtk-theme-git`\* | same author and packaged; one Kvantum variant for the GTK light/dark family |
| Matcha | `kvantum-theme-matcha-git`\* | `matcha-gtk-theme`\* | same author; local Kvantum-only candidate pins the audited source and patches the tree header |
| WhiteSur | `kvantum-theme-whitesur-git`\* | `whitesur-gtk-theme-git`\* | vinceliuice, alive (GTK Jul 2026) |
| Orchis | `kvantum-theme-orchis-git`\* | `orchis-theme` | vinceliuice, alive |
| Catppuccin | `kvantum-theme-catppuccin-git`\* (56 variants) | `catppuccin-gtk-theme-git`\* (Fausto-Korpsvart) | both sides alive |
| Materia | `kvantum-theme-materia` | `materia-gtk-theme` | the only 100% official-repos pair; upstream quiet for years |

Matcha's GTK half is still maintained, while the KDE repository's `master` has
not changed since August 2020. The local Kvantum-only recipe under `recipes/`
pins the audited commit, backports the tree-header fix from upstream PR #5 and
packages only `Matcha-sea`/`Matcha-sea-dark`. Both variants load with current
Qt 6/Kvantum and the DMS detector selects the correct light/dark half. It is a
local candidate, not an AUR takeover; publication still needs coordination with
the current AUR maintainer.

Without a packaged Kvantum half: Colloid, Graphite and Fluent (Fluent's has
been orphaned since 2020) — out until someone packages them.

### The reference desktop (verified 2026-12-19)

The combination this catalogue feeds, running in production:
Dux Desktop 2.2 + [dms-theme-sync ≥ 0.22](https://github.com/arqueon/dms-theme-sync)
with Dux as the single appearance authority, **Automatic** toolkit propagation,
`qt6ct-kde` instead of stock `qt6ct`, and the complete pair of the active GTK theme
(currently native `Breeze` / `Breeze-Dark` bridged to live Matugen colors in GTK 3/4 via
`dms-theme-sync-gtk.css`). On every apply, the Qt path resolves automatically:
native Qt pair (Breeze) → Kvantum pair if present → Kvantum rendering of the Dux
palette → palette via `qt6ct-kde` → follow GTK. The plugin probes what is installed
(`--probe-qt`), checks `libqt6ct.so` vs `libQt6Core.so.6` ABI compatibility through
`/usr/lib/qt6/bin/qtplugininfo`, synchronizes `[WM]` / `[KDE]` / `[Colors:*]` in
`kdeglobals`, and optionally exposes GTK, Qt/KDE, Fontconfig and Kvantum configuration
read-only to Flatpaks.

### Documented optionals (`optdepends`)

Nothing installs these; they are the curated menu of alternatives, each with
its rationale in the `PKGBUILD`:

| Scope | Packages |
|---|---|
| Engine & Qt (`engine`, `qt`) | `flatpak` (sandboxed GTK/Qt/KDE overrides) · `qtengine`\* (alternative Qt 6 platform theme consumer) |
| GTK themes | `qogir-gtk-theme-git`\* · `lavanda-gtk-theme-git`\* · `matcha-gtk-theme`\* · `catppuccin-gtk-theme-git`\* (the live one; see `recipes/`) · `colloid-gtk-theme-git`\* · `orchis-theme` · `fluent-gtk-theme-git`\* · `whitesur-gtk-theme-git`\* · `graphite-gtk-theme-git`\* · the Fausto-Korpsvart family by palette: `gruvbox-gtk-theme-git`\* · `tokyonight-gtk-theme-git`\* · `everforest-gtk-theme-git`\* · `kanagawa-gtk-theme-git`\* · `rose-pine-gtk-theme`\* |
| Qt pairs (in `unified`) | `kvantum-qt5` · `kvantum-theme-qogir-git`\* · `kvantum-theme-lavanda-git`\* · `kvantum-theme-matcha-git`\* (local candidate; see `recipes/`) · `kvantum-theme-whitesur-git`\* · `kvantum-theme-orchis-git`\* · `kvantum-theme-catppuccin-git`\* · `kvantum-theme-materia` + `materia-gtk-theme` |
| Cursors | `catppuccin-cursors-latte`\* (light mode) · `bibata-cursor-theme`\* · `capitaine-cursors` · `phinger-cursors`\* · `adwaita-cursors` · `vimix-cursors` (official, vinceliuice) · `nordzy-cursors`\* · `xcursor-simp1e`\* · `googledot-cursor-theme`\* · `notwaita-cursor-theme`\* — the XCursor alias sets of these last five not audited yet |
| Fonts | `maplemono-nf`\* · `maplemono-variable`\* · `ttf-monaspace-variable` (replaces `otf-monaspace`: variable axes, official repo) · `ttf-iosevka-nerd` · `ttf-fira-code` · `ttf-jetbrains-mono-nerd` (for terminals without *font fallback*) · `adwaita-fonts` · `otf-geist-mono-nerd` · `ttf-geist`\* · `ttf-geist-mono-variable`\* · `otf-intel-one-mono`† · `ttf-commit-mono`\* · `ttf-0xproto`\* · `ttf-manrope`\* |
| Login/boot (in `login`) | `sddm-silent-theme`\* · `where-is-my-sddm-theme-git`\* · `plymouth-theme-catppuccin-mocha-git`\* |

### Separate by design: the typographic pairs

The meta does **not** include `arqueon-desktop-fonts-pairings`: those are
layout fonts, not desktop fonts. The two pairs are **Archivo + Archivo
Narrow + Piazzolla** and **Libre Franklin + Source Serif 4 + Spline Sans
Mono**; until now they lived as loose files in `~/.local/share/fonts`, and
all six families turn out to be packaged — in variable builds, which is what
the loose files were. Install it separately when needed:

```sh
paru -S --needed --asdeps --noconfirm --skipreview \
  ttf-archivo-variable ttf-archivo-narrow \
  ttf-piazzolla-variable ttf-spline-sans-mono
(cd recipes/otf-impallari-libre-franklin && makepkg --noconfirm)   # the AUR one doesn't build
sudo pacman -U --needed --noconfirm \
  recipes/otf-impallari-libre-franklin/ttf-impallari-libre-franklin-*.pkg.tar.zst
(cd recipes/arqueon-desktop-fonts-pairings && makepkg -si --needed --noconfirm)
```

To update after pulling new repository changes, repeat the AUR prerequisite
command and run `makepkg -si --needed --noconfirm` at the repository root.
Update the separate font pairings only if you installed them. Old package files
in the working tree are not installation targets and may be removed after a
successful upgrade.

## Decisions best not reopened

**There is no GTK4 theme.** libadwaita ignores `~/.themes` and
`gtk-theme-name` entirely. It only obeys the color overrides in
`~/.config/gtk-4.0/gtk.css` — which is what matugen writes — and the
portal's `color-scheme`. Anything sold as a "GTK4 theme" is decorative.

**Gradience and `catppuccin/gtk` are dead.** The former archived in July
2024 and gone from the AUR; the latter archived *deliberately* in June 2024
("GTK is a nightmare to consistently theme", issue #262). Beware the
`catppuccin-gtk-theme-mocha` package, which still points at the dead repo:
the live one is `catppuccin-gtk-theme-git`, by Fausto-Korpsvart — whose
family (9 palettes under one author: Catppuccin, Gruvbox, Tokyo Night, Rosé
Pine, Everforest, Nightfox, Kanagawa, Solarized Osaka, Material) is the
reference living upstream in 2026. Also frozen and out: `dracula-gtk-theme`
(2023) and `nordic-theme` (2022).

**Dux Icons** generates application, folder and file icons from the Dux
palette. Through Dux 2.2.0, the AUR package installs `/usr/bin/dux-icons`;
starting in Dux 2.2.1+, Dux embeds the generator directly in `/usr/bin/dms`
(the standalone package stays in `arqueon-desktop-icons` while distro repos
ship 2.2.0 and pre-2.2 fallback paths remain supported). The catalogue keeps
Adwaita, hicolor and Breeze for desktop and application fallbacks.
It does not remove previously installed packages or cursor themes.

**Adwaita and Breeze are not decoration.** GTK and Qt fall back to them when
a theme is missing an icon. They stay installed, always.

**Nerd Fonts via fallback, not patching.** `ttf-nerd-fonts-symbols` plus one
fontconfig rule serves the icon glyphs without duplicating families or
losing ligatures and variable axes. Installing patched fonts only makes
sense for terminals without *font fallback*.

**Catppuccin cursors.** They are generated from Bibata's SVG source, so the
XCursor alias set is complete — an incomplete alias set is what makes Qt and
Electron fall back to the X11 arrow. All 16 accents come in one package,
which is the only "recoloring" possible: XCursor themes are bitmaps
pre-rendered per size and cannot be tinted on the fly.

**`hyprcursor` is useless on niri**, which draws the cursor via XCursor.

**`ttf-ms-fonts` stays out.** Its EULA forbids redistribution.
`ttf-liberation` is metric-compatible and clean-licensed.

**`kvantum` is optional.** `qt6ct` with the matugen palette already gives
color consistency; Kvantum only adds SVG-drawn widgets, and demands a theme
of its own. Selecting the `kvantum` style without it installed makes Qt fall
back to Fusion without warning.

## `recipes/` — local PKGBUILDs

Build fixes for broken AUR packages and narrowly scoped maintenance candidates.
Each recipe explains its divergence and publication boundary.

- `material-bibata-cursor` — reproducibly builds the 28
  `Bibata-Material-*` accent variants used by dms-theme-sync. Both the colour
  generator and Bibata sources are pinned, and the result is installed
  system-wide under `/usr/share/icons` instead of writing loose files to
  `~/.icons`.

```sh
cd recipes/material-bibata-cursor && makepkg -si --needed --noconfirm
```

- `kvantum-theme-matcha-git` — Kvantum-only maintenance candidate pinned to
  Matcha-kde commit `a3b247b`. It packages the Sea light/dark pair, backports
  upstream PR #5, validates both SVGs and excludes the unported Plasma/SDDM
  assets. The existing AUR package has a maintainer, so this is local until a
  contribution or co-maintenance handoff is agreed.

```sh
cd recipes/kvantum-theme-matcha-git && makepkg --cleanbuild --force --check --noconfirm
```

- `catppuccin-gtk-theme-git` — upstream's `install.sh` ends in a
  "Session Integration" step that applies the theme to the session: it calls
  `xfconf-query`. Inside makepkg's fakeroot there is no session and no
  D-Bus, so it aborts with `Failed to init libxfconf`. Before that it asks
  two interactive questions, which a build must not do either. The
  `install.sh` itself provides the way out (`themes/install.sh:127`): with
  `BATCH_MODE=true` it skips the menu and never reaches the session
  integration. The AUR PKGBUILD doesn't use it. One line.

```sh
cd recipes/catppuccin-gtk-theme-git && makepkg -si --needed --noconfirm
```

- `otf-impallari-libre-franklin` (and its `ttf-` half) — the AUR PKGBUILD
  downloads `archive/master.zip` — a moving target — and validates it
  against an md5 baked in 2020. Upstream has pushed since ("Roman v3.007",
  Sep 2025), so the checksum will never match again. The recipe pins the
  source to the commit and sets `epoch=1` so paru doesn't "update" it back
  to the broken 4.015 (upstream renumbered versions downwards).

```sh
cd recipes/otf-impallari-libre-franklin && makepkg --noconfirm
sudo pacman -U --needed --noconfirm ttf-impallari-libre-franklin-*.pkg.tar.zst
```

## Verification

The installer has an isolated command-stub test: it exercises the base and
`--all` paths, verifies every package transaction is noninteractive, and
ensures Catppuccin GTK is built from the local batch-mode recipe:

```sh
bash -n install.sh tests/test-install.sh
shellcheck install.sh tests/test-install.sh
tests/test-install.sh
```

Package names are not written from memory. Before touching the `PKGBUILD`:

```sh
makepkg --printsrcinfo > .SRCINFO
awk -F' = ' '/^\tdepends|^\toptdepends/{print $2}' .SRCINFO |
  cut -d: -f1 | sort -u | grep -v '^arqueon-' |
  while IFS= read -r p; do
    pacman -Si "$p" >/dev/null 2>&1 && { echo "official $p"; continue; }
    c=$(curl -sf "https://aur.archlinux.org/rpc/?v=5&type=info&arg[]=$p" |
        grep -o '"resultcount":[0-9]*' | cut -d: -f2)
    [ "${c:-0}" -gt 0 ] && echo "AUR     $p" || echo "MISSING $p"
  done
```

It earns its keep: `ttf-maplemono-nf` does not exist (it's `maplemono-nf`),
and `surfn-horst-red-icons-git` is not in the AUR either, despite installing
without complaint from a personal repo.
