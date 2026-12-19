# Zed with Dux 2.2

1. Enable **Zed** in Dux's application templates. Change the palette once to generate `~/.config/zed/themes/dank-zed-theme.json`.
2. Merge the [theme property](settings.fragment.json) into your existing Zed settings. Leave the other keys in place. If you prefer a transparent background, use **DankShell Light Transparent** and **DankShell Dark Transparent**.
3. Switch between light and dark in Dux. Zed should follow the system and the generated file should contain the four names above and in the fragment. Reopen Zed if it cached the previous theme.

The [template](../dux/templates/dank-zed.json) uses both Material colors and Dux's ANSI palette. The [native registration](../dux/configs/zed.toml) shows the destination. Let Dux manage this file. Keep custom edits in a separate theme so the next generation preserves them.
