"""
Product Detail View Component
"""
import flet as ft
from src.models.product import Product
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT, ACCENT_TERRACOTTA, STATUS_LIGHT_GREEN
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text, price_text, RADIUS_LG
from src.utils.formatters import format_price, format_price_per_meter
from src.components.primary_button import PrimaryButton
from src.components.quantity_selector import QuantitySelector

def ProductDetailView(
    product: Product,
    is_favorite: bool = False,
    on_toggle_favorite: callable = None,
    on_add_to_cart: callable = None,
    on_back: callable = None
) -> ft.Control:
    # State for selected meters
    meters_ref = ft.Ref[int]()
    meters_ref.current = 1

    meters_text_ref = ft.Ref[ft.Text]()

    fav_ref = ft.Ref[bool]()
    fav_ref.current = is_favorite

    def handle_quantity_change(new_val: int):
        meters_ref.current = new_val
        if meters_text_ref.current:
            total_calc = product.price_per_meter * new_val
            meters_text_ref.current.value = f"Total: {format_price(total_calc)} ({new_val} m)"
            meters_text_ref.current.update()

    def handle_add():
        if on_add_to_cart:
            on_add_to_cart(product, meters_ref.current)

    # Specs pill tags
    def spec_badge(label: str, value: str):
        return ft.Container(
            content=ft.Row(
                controls=[
                    secondary_text(f"{label}: ", color=TEXT_SECONDARY),
                    ft.Text(value, size=13, weight=ft.FontWeight.W_600, color=TEXT_PRIMARY, font_family="Poppins")
                ],
                spacing=2
            ),
            bgcolor="#F0EEE9",
            border_radius=ft.BorderRadius.all(8),
            padding=ft.Padding.symmetric(horizontal=10, vertical=6)
        )

    # Favorite button
    fav_icon_btn = ft.IconButton(
        icon=ft.Icons.FAVORITE if is_favorite else ft.Icons.FAVORITE_BORDER,
        icon_color=ACCENT_TERRACOTTA if is_favorite else TEXT_SECONDARY,
        icon_size=24,
        bgcolor=WHITE_SURFACE,
        tooltip="Agregar a favoritos",
        on_click=lambda e: on_toggle_favorite(product) if on_toggle_favorite else None
    )

    # Image with back and favorite action overlay
    image_stack = ft.Stack(
        controls=[
            ft.Image(
                src=product.image_path,
                height=300,
                width=float("inf"),
                fit=ft.BoxFit.COVER,
                border_radius=RADIUS_LG
            ),
            ft.Container(
                content=ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color=TEXT_PRIMARY,
                    bgcolor=ft.Colors.with_opacity(0.85, WHITE_SURFACE),
                    on_click=lambda e: on_back() if on_back else None
                ),
                top=12,
                left=12
            ),
            ft.Container(
                content=fav_icon_btn,
                top=12,
                right=12
            )
        ]
    )

    lbl_name = heading_large(product.name)
    lbl_price = ft.Text(
        value=format_price_per_meter(product.price_per_meter),
        size=22,
        weight=ft.FontWeight.BOLD,
        color=PRIMARY_OLIVE,
        font_family="Poppins"
    )

    specs_row = ft.Row(
        controls=[
            spec_badge("Calidad", product.quality),
            spec_badge("Color", product.color),
            spec_badge("Ancho", product.width),
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=8
    )

    stock_text = f"Stock disponible: {product.stock} m"
    stock_indicator = ft.Row(
        controls=[
            ft.Icon(
                ft.Icons.CHECK_CIRCLE_OUTLINED if product.stock > 0 else ft.Icons.CANCEL_OUTLINED,
                color=PRIMARY_OLIVE if product.stock > 0 else ACCENT_TERRACOTTA,
                size=18
            ),
            ft.Text(
                stock_text,
                size=14,
                weight=ft.FontWeight.W_500,
                color=PRIMARY_OLIVE if product.stock > 0 else ACCENT_TERRACOTTA,
                font_family="Poppins"
            )
        ],
        spacing=6
    )

    description_section = ft.Column(
        controls=[
            heading_medium("Descripción"),
            body_text(product.description, color=TEXT_PRIMARY)
        ],
        spacing=6
    )

    quantity_row = ft.Row(
        controls=[
            ft.Text("Cantidad (metros):", size=14, weight=ft.FontWeight.W_600, color=TEXT_PRIMARY, font_family="Poppins"),
            QuantitySelector(
                value=meters_ref.current,
                on_change=handle_quantity_change,
                min_value=1,
                max_value=product.stock
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )

    total_meters_text = ft.Text(
        ref=meters_text_ref,
        value=f"Total: {format_price(product.price_per_meter)} (1 m)",
        size=16,
        weight=ft.FontWeight.BOLD,
        color=TEXT_PRIMARY,
        font_family="Poppins"
    )

    btn_add_to_cart = PrimaryButton(
        text="Agregar al carrito",
        icon=ft.Icons.SHOPPING_BAG,
        on_click=lambda e: handle_add(),
        expand=True,
        height=52
    )

    content_scroll = ft.Column(
        controls=[
            image_stack,
            ft.Container(height=8),
            ft.Row(controls=[lbl_name], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            lbl_price,
            ft.Container(height=4),
            specs_row,
            ft.Container(height=8),
            stock_indicator,
            ft.Divider(height=1, color=BORDER_LIGHT),
            description_section,
            ft.Divider(height=1, color=BORDER_LIGHT),
            quantity_row,
            ft.Row(controls=[total_meters_text], alignment=ft.MainAxisAlignment.END),
            ft.Container(height=12),
            btn_add_to_cart,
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
