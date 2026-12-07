-- Adjust Omarchy's floating-workspace titlebars when the plugin is initialized.
local configure = hl.config
hl.config = function(settings)
  local bars = settings.plugin and settings.plugin.hyprbars
  if bars and bars.bar_buttons_alignment == "right" then
    bars.bar_buttons_alignment = "left"
    bars.bar_text_align = "center"
  end
  return configure(settings)
end

local load_plugin = hl.plugin.load
local wrapped_bars
hl.plugin.load = function(path, ...)
  local result = load_plugin(path, ...)
  if path ~= "/usr/lib/omarchy-hyprland-titlebars/titlebars.so" then
    return result
  end

  local bars = hl.plugin.hyprbars
  if bars and bars ~= wrapped_bars then
    local add_button = bars.add_button
    local maximize
    bars.add_button = function(button)
      if button.icon == "□" then
        maximize = button
        return
      end
      add_button(button)
      if button.icon == "−" and maximize then
        add_button(maximize)
        maximize = nil
      end
    end
    wrapped_bars = bars
  end
  return result
end
