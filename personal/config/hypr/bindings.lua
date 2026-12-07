-- Keep only your personal keybinding overrides here. Add new bindings with
-- o.bind or replace defaults with o.rebind.

-- See current bindings and descriptions:
--   omarchy menu keybindings --print

-- To disable every Omarchy default binding, set this in
-- ~/.config/hypr/hyprland.lua before require("default.hypr.omarchy"), then add
-- only the bindings you want below:
--   omarchy_default_bindings = false

-- To disable all preinstalled app/webapp bindings, set:
--   omarchy_preinstalled_bindings = false

-- Add a new binding.
-- o.bind("SUPER + SHIFT + R", "SSH", "alacritty -e ssh your-server")

-- Change an existing binding. o.rebind takes the same arguments as o.bind.
-- This example replaces the default file manager with Flea.
-- o.rebind("SUPER + SHIFT + F", "File manager", { launch = "flea" })

-- Disable a default binding without replacing it.
-- hl.unbind("SUPER + SHIFT + B")

-- Logitech MX Keys examples:
-- o.bind("SUPER + H", nil, "voxtype record toggle")
-- o.bind("SUPER + PERIOD", nil, { panel = "omarchy.emojis" })

-- Fn dictation. A short tap waits for a second tap; a hold starts recording.
do
  local hold_ms = 180
  local double_tap_ms = 320
  local gesture = "idle"
  local generation = 0

  local function transition(next_gesture)
    gesture = next_gesture
    generation = generation + 1
  end

  local function after(milliseconds, action)
    local expected = generation
    hl.timer(function()
      if generation == expected then
        action()
      end
    end, { type = "oneshot", timeout = milliseconds })
  end

  local function press()
    if gesture == "latched" then
      transition("idle")
      hl.exec_cmd("/usr/bin/superwhisper stop")
    elseif gesture == "first_tap" then
      transition("latched")
      hl.exec_cmd("/usr/bin/superwhisper start")
    else
      transition("pressed")
      after(hold_ms, function()
        transition("holding")
        hl.exec_cmd("/usr/bin/superwhisper start")
      end)
    end
  end

  local function release()
    if gesture == "holding" then
      transition("idle")
      hl.exec_cmd("/usr/bin/superwhisper stop")
    elseif gesture == "pressed" then
      transition("first_tap")
      after(double_tap_ms, function()
        transition("idle")
      end)
    end
  end

  o.bind_hold("XF86Fn", "Start Fn dictation", press, "Finish held Fn dictation", release,
    { non_consuming = true })
end

-- The Apple keyboard sends F1/F2 directly in function-key-first mode.
o.bind("F1", "Lower screen brightness", "omarchy-brightness-display 5%-", { locked = true, repeating = true })
o.bind("F2", "Raise screen brightness", "omarchy-brightness-display +5%", { locked = true, repeating = true })

-- MacBook Air media row. Use Omarchy's existing media and audio actions.
o.bind("F3", "Rename in Files or focus next window", function()
  local window = hl.get_active_window()
  if window and (window.class or ""):lower() == "org.gnome.nautilus" then
    hl.dispatch(hl.dsp.send_key_state({ mods = "", key = "F2", state = "down" }))
    hl.timer(function()
      hl.dispatch(hl.dsp.send_key_state({ mods = "", key = "F2", state = "up" }))
    end, { timeout = 50, type = "oneshot" })
    return
  end

  hl.dispatch(hl.dsp.window.cycle_next())
  hl.dispatch(hl.dsp.window.bring_to_top())
end)
o.bind("F4", "Apps", "omarchy-shell omarchy.dock apps")
o.bind("F5", "Keyboard brightness down", "omarchy-brightness-keyboard down", { locked = true, repeating = true })
o.bind("F6", "Keyboard brightness up", "omarchy-brightness-keyboard up", { locked = true, repeating = true })
o.bind("F7", "Previous track", { ipc = "media.previous" }, { locked = true })
o.bind("F8", "Play or pause", { ipc = "media.playPause" }, { locked = true })
o.bind("F9", "Next track", { ipc = "media.next" }, { locked = true })
o.bind("F10", "Mute", { audio = "mute-toggle" }, { locked = true })
o.bind("F11", "Volume down", { audio = "lower" }, { locked = true, repeating = true })
o.bind("F12", "Volume up", { audio = "raise" }, { locked = true, repeating = true })

o.bind("CTRL + ALT + I", "Switch Superwhisper language", "$HOME/.local/bin/superwhisper-switch-language")

o.bind("CTRL + ALT + SUPER + S", "Show or hide v2rayN", hl.dsp.workspace.toggle_special("v2rayn"))

o.bind("code:49", "Toggle Quake console with the key left of 1", hl.dsp.workspace.toggle_special("qconsole"))

-- Let applications keep their normal Escape behavior.
o.bind("Escape", "Exit full screen", function()
  local window = hl.get_active_window()
  if window and (window.fullscreen or 0) >= 2 then
    hl.dispatch(hl.dsp.window.fullscreen({ mode = "fullscreen", action = "unset", window = window }))
  end
end, { non_consuming = true })

o.bind("SUPER + E", "Screenshot region", "omarchy-capture-screenshot region")
