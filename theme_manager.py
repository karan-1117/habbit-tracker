# theme_manager.py
import customtkinter as ctk

# 🎨 Available Themes (mode, color)
THEMES = {
    "🌙 Dark": ("dark", "green"),     # Dark Mode + Green Theme
    "🌞 Light": ("light", "blue"),    # Light Mode + Blue Theme
    
}

# 🔄 Currently chosen Theme
current_theme = "🌙 Dark"

def apply_theme(theme_name: str):
    """✨ Apply the selected theme with style ✨"""
    global current_theme
    if theme_name in THEMES:
        mode, color = THEMES[theme_name]
        ctk.set_appearance_mode(mode)
        ctk.set_default_color_theme(color)
        current_theme = theme_name
