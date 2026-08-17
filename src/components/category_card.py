"""
Category Card Component
"""
import flet as ft
from src.models.category import Category
from src.utils.colors import BEIGE, PRIMARY_OLIVE, TEXT_PRIMARY, WHITE_SURFACE
from src.utils.styles import RADIUS_ROUND, SHADOW_SOFT

def CategoryCard(
    category: Category,
    is_selected: bool = False,
    on_click: callable = None
) -> ft.Container:
    bg = PRIMARY_OLIVE if is_selected else WHITE_SURFACE
    text_color = WHITE_SURFACE if is_selected else TEXT_PRIMARY

    # Circle image container
    img_circle = ft.Container(
        content=ft.Image(
            src=category.image_path,
            width=56,
            height=56,
            fit=ft.BoxFit.COVER,
            border_radius=RADIUS_ROUND
        ),
        width=56,
        height=56,
        border_radius=RADIUS_ROUND,
        border=ft.Border.all(2, PRIMARY_OLIVE if is_selected else BEIGE)
    )

    lbl = ft.Text(
        value=category.name,
        size=13,
        weight=ft.FontWeight.W_600 if is_selected else ft.FontWeight.W_500,
        color=text_color,
        font_family="Poppins"
    )

    card = ft.Container(
        content=ft.Column(
            controls=[img_circle, lbl],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6
        ),
        padding=ft.Padding.all(8),
        bgcolor=bg,
        border_radius=ft.BorderRadius.all(16),
        shadow=SHADOW_SOFT,
        on_click=lambda e: on_click(category) if on_click else None,
        ink=True
    )
    return card
