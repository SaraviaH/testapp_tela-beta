"""
Login View
"""
import os
import flet as ft
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text
from src.components.primary_button import PrimaryButton
from src.components.secondary_button import SecondaryButton
from src.services.storage_service import storage
from src.data.mock_data import DEMO_USER

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "images"))

def LoginView(
    on_login_success: callable,
    on_navigate_register: callable
) -> ft.Control:
    logo_path = os.path.join(ASSETS_DIR, "logo_tela_boutique.png")
    banner_path = os.path.join(ASSETS_DIR, "banner_telas.png")

    email_field = ft.TextField(
        value="juan.diaz@email.com",
        label="Correo electrónico",
        prefix_icon=ft.Icons.EMAIL_OUTLINED,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    password_field = ft.TextField(
        value="123456",
        label="Contraseña",
        prefix_icon=ft.Icons.LOCK_OUTLINED,
        password=True,
        can_reveal_password=True,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    error_text = ft.Text("", color="red", size=13, visible=False, font_family="Poppins")

    def handle_login(e):
        email = email_field.value.strip()
        pwd = password_field.value.strip()
        user = storage.authenticate_user(email, pwd)
        if user:
            error_text.visible = False
            on_login_success(user)
        else:
            error_text.value = "Correo o contraseña incorrectos"
            error_text.visible = True
            error_text.update()

    def handle_demo_login(e):
        user = storage.authenticate_user(DEMO_USER.email, "123456")
        if user:
            on_login_success(user)

    def handle_forgot_password(e):
        error_text.value = "Se envió un enlace de recuperación simulado a tu correo."
        error_text.color = PRIMARY_OLIVE
        error_text.visible = True
        error_text.update()

    card_content = ft.Column(
        controls=[
            ft.Image(src=logo_path, width=80, height=80, fit=ft.BoxFit.CONTAIN),
            heading_large("Tela Boutique"),
            secondary_text("Calidad que se siente"),
            ft.Container(height=16),
            heading_medium("Iniciar sesión"),
            secondary_text("Bienvenido de nuevo"),
            ft.Container(height=12),
            email_field,
            password_field,
            ft.TextButton(
                content="¿Olvidaste tu contraseña?",
                style=ft.ButtonStyle(color=TEXT_SECONDARY),
                on_click=handle_forgot_password
            ),
            error_text,
            ft.Container(height=12),
            PrimaryButton(text="Iniciar sesión", on_click=handle_login, expand=True),
            ft.Container(height=8),
            SecondaryButton(text="Usuario de prueba", on_click=handle_demo_login, expand=True, bg_color=BEIGE),
            ft.Container(height=12),
            ft.Row(
                controls=[
                    secondary_text("¿No tienes cuenta?"),
                    ft.TextButton(
                        content="Regístrate",
                        style=ft.ButtonStyle(color=PRIMARY_OLIVE),
                        on_click=lambda e: on_navigate_register()
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER
            )
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=4
    )

    form_card = ft.Container(
        content=card_content,
        width=420,
        bgcolor=WHITE_SURFACE,
        border_radius=ft.BorderRadius.all(20),
        padding=ft.Padding.all(24),
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.with_opacity(0.08, "#000000"))
    )

    bottom_image = ft.Image(
        src=banner_path,
        height=140,
        width=420,
        fit=ft.BoxFit.COVER,
        border_radius=ft.BorderRadius.only(bottom_left=20, bottom_right=20)
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                form_card,
                bottom_image
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=0
        ),
        bgcolor=CREAM_BG,
        expand=True,
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.all(16)
    )
