"""
Secondary Boutique Button Component
"""
import flet as ft
from src.utils.colors import BORDER_LIGHT, TEXT_PRIMARY, WHITE_SURFACE, BEIGE
from src.utils.styles import RADIUS_MD

def SecondaryButton(
    text: str,
    on_click: callable = None,
    icon: str = None,
    expand: bool = False,
    height: float = 48,
    bg_color: str = WHITE_SURFACE
) -> ft.Container:
    content_controls = []
    if icon:
        content_controls.append(ft.Icon(icon, color=TEXT_PRIMARY, size=18))
    content_controls.append(
        ft.Text(
            text,
            size=14,
            weight=ft.FontWeight.W_500,
            color=TEXT_PRIMARY,
            font_family="Poppins"
        )
    )

    btn = ft.Container(
        content=ft.Row(
            controls=content_controls,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8
        ),
        bgcolor=bg_color,
        border=ft.Border.all(1, BORDER_LIGHT),
        border_radius=RADIUS_MD,
        height=height,
        padding=ft.Padding.symmetric(horizontal=16),
        on_click=on_click,
        animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        ink=True,
    )
    if expand:
        btn.expand = True
    return btn
