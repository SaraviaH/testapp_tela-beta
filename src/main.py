"""
Tela Boutique - Main Application Entry Point
Built with Python & Flet
"""
import os
import sys

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import flet as ft
from src.navigation.app_router import AppRouter

def main(page: ft.Page):
    # Window initial dimensions for desktop/mobile preview
    page.window.width = 440
    page.window.height = 840
    page.window.min_width = 340
    page.window.min_height = 600
    page.title = "Tela Boutique - Tienda de Telas"

    # Configure Google Fonts
    page.fonts = {
        "Poppins": "https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap"
    }
    page.theme = ft.Theme(font_family="Poppins")

    # Initialize Router
    router = AppRouter(page)

if __name__ == "__main__":
    assets_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "assets"))
    
    # Check if web mode requested via command line flag
    if "--web" in sys.argv:
        port = 8550
        print(f"Launching Tela Boutique Web App on http://localhost:{port}...")
        ft.run(main, assets_dir=assets_path, view=ft.AppView.WEB_BROWSER, port=port)
    else:
        ft.run(main, assets_dir=assets_path)
