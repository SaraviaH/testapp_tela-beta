"""
Favorites View Component
"""
import flet as ft
from typing import List
from src.models.product import Product
from src.utils.colors import CREAM_BG
from src.utils.styles import heading_medium
from src.components.product_card import ProductCard
from src.components.empty_state import EmptyState
from src.components.primary_button import PrimaryButton
from src.data.mock_data import INITIAL_PRODUCTS

def FavoritesView(
    favorites_ids: List[str],
    on_select_product: callable,
    on_toggle_favorite: callable,
    on_add_to_cart: callable,
    on_navigate_catalog: callable
) -> ft.Control:
    fav_set = set(favorites_ids or [])
    fav_products = [p for p in INITIAL_PRODUCTS if p.id in fav_set]

    if not fav_products:
        empty = EmptyState(
            icon=ft.Icons.FAVORITE_BORDER,
            title="Aún no tienes favoritos",
            subtitle="Guarda las telas que más te gusten haciendo clic en el icono de corazón.",
            action_button=PrimaryButton(
                text="Descubrir telas",
                on_click=lambda e: on_navigate_catalog()
            )
        )
        return ft.Container(content=empty, bgcolor=CREAM_BG, expand=True)

    cards = [
        ProductCard(
            product=p,
            is_favorite=True,
            on_click=on_select_product,
            on_toggle_favorite=on_toggle_favorite,
            on_add_to_cart=on_add_to_cart
        )
        for p in fav_products
    ]

    # Grid rows (2 cols)
    rows = []
    for i in range(0, len(cards), 2):
        chunk = cards[i:i + 2]
        row_controls = [ft.Container(content=c, expand=True) for c in chunk]
        while len(row_controls) < 2:
            row_controls.append(ft.Container(expand=True))
        rows.append(ft.Row(controls=row_controls, spacing=12))

    content_scroll = ft.Column(
        controls=[
            heading_medium(f"Mis Favoritos ({len(fav_products)})"),
            ft.Container(height=8),
            ft.Column(controls=rows, spacing=12),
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
