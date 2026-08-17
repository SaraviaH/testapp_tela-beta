"""
Product Card Component
"""
import flet as ft
from src.models.product import Product
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, WHITE_SURFACE, TEXT_PRIMARY,
    TEXT_SECONDARY, BORDER_LIGHT, ACCENT_TERRACOTTA, STATUS_LIGHT_GREEN
)
from src.utils.styles import RADIUS_MD, SHADOW_SOFT, product_title, price_text, secondary_text
from src.utils.formatters import format_price_per_meter

def ProductCard(
    product: Product,
    is_favorite: bool = False,
    on_click: callable = None,
    on_toggle_favorite: callable = None,
    on_add_to_cart: callable = None
) -> ft.Container:
    fav_icon = ft.IconButton(
        icon=ft.Icons.FAVORITE if is_favorite else ft.Icons.FAVORITE_BORDER,
        icon_color=ACCENT_TERRACOTTA if is_favorite else TEXT_SECONDARY,
        icon_size=20,
        bgcolor=ft.Colors.with_opacity(0.85, WHITE_SURFACE),
        style=ft.ButtonStyle(shape=ft.CircleBorder()),
        on_click=lambda e: on_toggle_favorite(product) if on_toggle_favorite else None,
    )

    # Stock pill
    stock_text = f"Stock: {product.stock}m" if product.stock > 0 else "Agotado"
    stock_color = PRIMARY_OLIVE if product.stock > 0 else ACCENT_TERRACOTTA
    stock_bg = STATUS_LIGHT_GREEN if product.stock > 0 else "#FADBD8"
    
    stock_badge = ft.Container(
        content=ft.Text(
            stock_text,
            size=10,
            weight=ft.FontWeight.BOLD,
            color=stock_color,
            font_family="Poppins"
        ),
        bgcolor=stock_bg,
        border_radius=ft.BorderRadius.all(6),
        padding=ft.Padding.symmetric(horizontal=6, vertical=2)
    )

    # Image container with Favorite button overlay
    img_container = ft.Stack(
        controls=[
            ft.Image(
                src=product.image_path,
                height=140,
                width=float("inf"),
                fit=ft.BoxFit.COVER,
                border_radius=ft.BorderRadius.only(top_left=12, top_right=12)
            ),
            ft.Container(
                content=fav_icon,
                top=6,
                right=6
            ),
            ft.Container(
                content=stock_badge,
                bottom=6,
                left=6
            )
        ]
    )

    # Details
    lbl_name = product_title(product.name)
    lbl_quality = secondary_text(f"{product.quality} • {product.color}")
    lbl_price = price_text(format_price_per_meter(product.price_per_meter), color=PRIMARY_OLIVE)

    # Quick Add Button
    btn_add = ft.IconButton(
        icon=ft.Icons.ADD_SHOPPING_CART,
        icon_color=WHITE_SURFACE,
        bgcolor=PRIMARY_OLIVE,
        icon_size=18,
        tooltip="Agregar al carrito",
        on_click=lambda e: on_add_to_cart(product) if on_add_to_cart else None
    )

    card_content = ft.Column(
        controls=[
            img_container,
            ft.Container(
                content=ft.Column(
                    controls=[
                        lbl_name,
                        lbl_quality,
                        ft.Row(
                            controls=[lbl_price, btn_add],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER
                        )
                    ],
                    spacing=4
                ),
                padding=ft.Padding.all(10)
            )
        ],
        spacing=0
    )

    return ft.Container(
        content=card_content,
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        shadow=SHADOW_SOFT,
        border=ft.Border.all(1, BORDER_LIGHT),
        on_click=lambda e: on_click(product) if on_click else None,
        ink=True
    )
