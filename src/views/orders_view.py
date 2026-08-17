"""
Orders List View Component
"""
import flet as ft
from typing import List
from src.models.order import Order
from src.utils.colors import CREAM_BG
from src.utils.styles import heading_medium
from src.components.order_card import OrderCard
from src.components.empty_state import EmptyState
from src.components.primary_button import PrimaryButton

def OrdersView(
    orders: List[Order],
    on_select_order: callable,
    on_navigate_catalog: callable
) -> ft.Control:
    if not orders:
        empty = EmptyState(
            icon=ft.Icons.RECEIPT_LONG_OUTLINED,
            title="Aún no tienes pedidos",
            subtitle="Tus compras de telas realizadas aparecerán guardadas en esta sección.",
            action_button=PrimaryButton(
                text="Ir al catálogo",
                on_click=lambda e: on_navigate_catalog()
            )
        )
        return ft.Container(content=empty, bgcolor=CREAM_BG, expand=True)

    cards = [
        OrderCard(
            order=o,
            on_click=on_select_order
        )
        for o in orders
    ]

    content_scroll = ft.Column(
        controls=[
            heading_medium(f"Mis pedidos ({len(orders)})"),
            ft.Container(height=8),
            ft.Column(controls=cards),
            ft.Container(height=24)
        ],
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )

    return ft.Container(
        content=content_scroll,
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
