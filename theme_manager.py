# theme_manager.py
import customtkinter as ctk

# उपलब्ध themes
THEMES = {
    "Light": ("light", "blue"),
    "Dark": ("dark", "green"),
    "Blue": ("light", "dark-blue")
}

current_theme = "Light"

def apply_theme(theme_name):
    """Apply selected theme."""
    global current_theme
    if theme_name in THEMES:
        mode, color = THEMES[theme_name]
        ctk.set_appearance_mode(mode)
        ctk.set_default_color_theme(color)
        current_theme = theme_name
