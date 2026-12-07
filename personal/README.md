# Rain's Omarchy

Personal customizations on top of Omarchy, kept beside the `rain` branch's code changes. Paths mirror the home directory: `config/` is `~/.config`, `Pictures/` is `~/Pictures`.

- `config/omarchy/plugins/rain.clock` — the bar clock, cloned from `omarchy.clock`, with a calendar popup and an hourly chime: a full-screen halo, the time and a bell on the hour. Right-click the clock to preview it.
- `config/omarchy/plugins/local.hourly-chime` — the earlier standalone hourly-chime widget, before it was merged into the clock.
- `config/omarchy/themes/zhongguofeng` — a warm Chinese-style theme.
- `config/omarchy/backgrounds/last-horizon` — extra wallpapers for the last-horizon theme.
- `config/omarchy/shell.json`, `shell.toml` — bar layout and shell settings.
- `config/omarchy/hooks/theme-set.d/10-owe-sync` — tells the owe daemon to refresh on a theme change.
- `config/hypr/` — Hyprland overrides, including `qconsole.lua`: the Quake console with drag-to-resize (omacom/omarchy#22313) and its spinning cyan and violet border.
- `Pictures/echo-wallpapers` — more last-horizon wallpapers and the scripts that drew them (`work/`).

To use one, copy it to the same place under your home directory; Hyprland and the Omarchy shell pick most of them up on reload.
