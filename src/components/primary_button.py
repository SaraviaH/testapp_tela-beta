"""
Primary Boutique Button Component
"""
import flet as ft
from src.utils.colors import PRIMARY_OLIVE, DARK_OLIVE, WHITE_SURFACE
from src.utils.styles import RADIUS_MD

def PrimaryButton(
    text: str,
    on_click: callable = None,
    icon: str = None,
    expand: bool = False,
    height: float = 48
) -> ft.Container:
    content_controls = []
    if icon:
        content_controls.append(ft.Icon(icon, color=WHITE_SURFACE, size=20))
    content_controls.append(
        ft.Text(
            text,
            size=14,
            weight=ft.FontWeight.W_600,
            color=WHITE_SURFACE,
            font_family="Poppins"
        )
    )

    btn = ft.Container(
        content=ft.Row(
            controls=content_controls,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8
        ),
        bgcolor=PRIMARY_OLIVE,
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
