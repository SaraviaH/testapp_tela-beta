"""
Cart Item Row Component
"""
import flet as ft
from src.models.cart_item import CartItem
from src.utils.colors import WHITE_SURFACE, BORDER_LIGHT, TEXT_PRIMARY, TEXT_SECONDARY, PRIMARY_OLIVE, ACCENT_TERRACOTTA
from src.utils.styles import RADIUS_MD, product_title, price_text, secondary_text
from src.utils.formatters import format_price, format_price_per_meter
from src.components.quantity_selector import QuantitySelector

def CartItemRow(
    item: CartItem,
    on_quantity_change: callable,
    on_remove: callable
) -> ft.Container:
    img = ft.Image(
        src=item.product.image_path,
        width=70,
        height=70,
        fit=ft.BoxFit.COVER,
        border_radius=RADIUS_MD
    )

    details = ft.Column(
        controls=[
            product_title(item.product.name),
            secondary_text(f"Color: {item.product.color} • Ancho: {item.product.width}"),
            price_text(format_price_per_meter(item.product.price_per_meter), color=TEXT_SECONDARY),
        ],
        spacing=2,
        expand=True
    )

    subtotal_label = price_text(format_price(item.subtotal), color=PRIMARY_OLIVE)

    qty_selector = QuantitySelector(
        value=item.meters,
        on_change=lambda new_qty: on_quantity_change(item.product.id, new_qty),
        min_value=1,
        max_value=item.product.stock
    )

    delete_btn = ft.IconButton(
        icon=ft.Icons.DELETE_OUTLINED,
        icon_color=ACCENT_TERRACOTTA,
        icon_size=20,
        tooltip="Eliminar producto",
        on_click=lambda e: on_remove(item.product.id)
    )

    return ft.Container(
        content=ft.Row(
            controls=[
                img,
                details,
                ft.Column(
                    controls=[
                        delete_btn,
                        subtotal_label,
                        qty_selector
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.END,
                    spacing=4
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=ft.Padding.all(12),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        margin=ft.Margin.only(bottom=10)
    )
