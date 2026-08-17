"""
Register View
"""
import os
import flet as ft
from src.utils.colors import (
    PRIMARY_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_large, heading_medium, secondary_text
from src.components.primary_button import PrimaryButton
from src.services.storage_service import storage

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "images"))

def RegisterView(
    on_register_success: callable,
    on_navigate_login: callable
) -> ft.Control:
    logo_path = os.path.join(ASSETS_DIR, "logo_tela_boutique.png")

    name_field = ft.TextField(
        label="Nombre completo",
        prefix_icon=ft.Icons.PERSON_OUTLINED,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    email_field = ft.TextField(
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

    def handle_register(e):
        name = name_field.value.strip()
        email = email_field.value.strip()
        pwd = password_field.value.strip()

        if not name or not email or not pwd:
            error_text.value = "Por favor completa todos los campos"
            error_text.visible = True
            error_text.update()
            return

        try:
            user = storage.register_user(email, pwd, name)
            error_text.visible = False
            on_register_success(user)
        except Exception as ex:
            error_text.value = str(ex)
            error_text.visible = True
            error_text.update()

    card_content = ft.Column(
        controls=[
            ft.Image(src=logo_path, width=70, height=70, fit=ft.BoxFit.CONTAIN),
            heading_large("Tela Boutique"),
            heading_medium("Crear cuenta"),
            secondary_text("Regístrate para comprar las mejores telas"),
            ft.Container(height=12),
            name_field,
            email_field,
            password_field,
            error_text,
            ft.Container(height=12),
            PrimaryButton(text="Registrarse", on_click=handle_register, expand=True),
            ft.Container(height=12),
            ft.Row(
                controls=[
                    secondary_text("¿Ya tienes una cuenta?"),
                    ft.TextButton(
                        content="Inicia sesión",
                        style=ft.ButtonStyle(color=PRIMARY_OLIVE),
                        on_click=lambda e: on_navigate_login()
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER
            )
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=4
    )

    return ft.Container(
        content=ft.Container(
            content=card_content,
            width=420,
            bgcolor=WHITE_SURFACE,
            border_radius=ft.BorderRadius.all(20),
            padding=ft.Padding.all(24),
            border=ft.Border.all(1, BORDER_LIGHT),
            shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.with_opacity(0.08, "#000000"))
        ),
        bgcolor=CREAM_BG,
        expand=True,
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.all(16)
    )
