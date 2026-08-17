"""
Order Card Component
"""
import flet as ft
from src.models.order import Order
from src.utils.colors import WHITE_SURFACE, BORDER_LIGHT, PRIMARY_OLIVE, TEXT_PRIMARY, TEXT_SECONDARY
from src.utils.styles import RADIUS_MD, SHADOW_SOFT, product_title, price_text, secondary_text
from src.utils.formatters import format_price
from src.components.status_badge import StatusBadge

def OrderCard(
    order: Order,
    on_click: callable = None
) -> ft.Container:
    total_meters = sum(item.meters for item in order.items)
    items_summary = f"{len(order.items)} productos ({total_meters} metros)"

    header_row = ft.Row(
        controls=[
            ft.Column(
                controls=[
                    product_title(order.order_number),
                    secondary_text(order.date_str)
                ],
                spacing=2
            ),
            StatusBadge(order.status)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )

    divider = ft.Divider(height=1, color=BORDER_LIGHT)

    footer_row = ft.Row(
        controls=[
            secondary_text(items_summary),
            price_text(format_price(order.total), color=PRIMARY_OLIVE)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                header_row,
                divider,
                footer_row
            ],
            spacing=8
        ),
        padding=ft.Padding.all(14),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT,
        on_click=lambda e: on_click(order) if on_click else None,
        ink=True,
        margin=ft.Margin.only(bottom=12)
    )
