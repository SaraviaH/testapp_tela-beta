"""
Profile View Component
"""
import flet as ft
from src.models.user import User
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT, ACCENT_TERRACOTTA
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text, RADIUS_MD, SHADOW_SOFT

def ProfileView(
    user: User,
    on_navigate_orders: callable,
    on_navigate_favorites: callable,
    on_logout: callable
) -> ft.Control:
    initials = user.avatar_initials if user else "JD"
    name = user.name if user else "Juan Díaz"
    email = user.email if user else "juan.diaz@email.com"

    avatar_circle = ft.Container(
        content=ft.Text(
            initials,
            size=26,
            weight=ft.FontWeight.BOLD,
            color=WHITE_SURFACE,
            font_family="Poppins"
        ),
        width=70,
        height=70,
        bgcolor=PRIMARY_OLIVE,
        border_radius=ft.BorderRadius.all(999),
        alignment=ft.Alignment.CENTER
    )

    header_card = ft.Container(
        content=ft.Row(
            controls=[
                avatar_circle,
                ft.Column(
                    controls=[
                        heading_medium(name),
                        secondary_text(email)
                    ],
                    spacing=2
                )
            ],
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=ft.Padding.all(20),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    def profile_option(icon: str, label: str, on_click: callable = None, is_danger: bool = False):
        color = ACCENT_TERRACOTTA if is_danger else TEXT_PRIMARY
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(icon, color=color, size=20),
                            ft.Text(label, size=15, weight=ft.FontWeight.W_500, color=color, font_family="Poppins")
                        ],
                        spacing=12
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=TEXT_SECONDARY, size=20)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            padding=ft.Padding.symmetric(horizontal=16, vertical=14),
            bgcolor=WHITE_SURFACE,
            border_radius=RADIUS_MD,
            border=ft.Border.all(1, BORDER_LIGHT),
            on_click=lambda e: on_click() if on_click else None,
            ink=True,
            margin=ft.Margin.only(bottom=8)
        )

    options_list = ft.Column(
        controls=[
            profile_option(ft.Icons.PERSON_OUTLINED, "Mis datos"),
            profile_option(ft.Icons.LOCATION_ON_OUTLINED, "Direcciones de entrega"),
            profile_option(ft.Icons.CREDIT_CARD_OUTLINED, "Métodos de pago"),
            profile_option(ft.Icons.RECEIPT_LONG_OUTLINED, "Mis pedidos", on_click=on_navigate_orders),
            profile_option(ft.Icons.FAVORITE_BORDER, "Favoritos", on_click=on_navigate_favorites),
            profile_option(ft.Icons.SETTINGS_OUTLINED, "Configuración"),
            profile_option(ft.Icons.LOGOUT, "Cerrar sesión", on_click=on_logout, is_danger=True),
        ]
    )

    content_scroll = ft.Column(
        controls=[
            heading_medium("Mi Perfil"),
            ft.Container(height=4),
            header_card,
            ft.Container(height=12),
            options_list,
            ft.Container(height=24)
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=12,
        expand=True
    )

    return ft.Container(
        content=content_scroll,
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
