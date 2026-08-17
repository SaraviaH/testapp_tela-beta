"""
Catalog View Component
"""
import flet as ft
from typing import List
from src.models.product import Product
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_medium, secondary_text
from src.components.search_bar import SearchBar
from src.components.product_card import ProductCard
from src.components.empty_state import EmptyState
from src.components.primary_button import PrimaryButton
from src.components.secondary_button import SecondaryButton
from src.data.mock_data import INITIAL_PRODUCTS

def CatalogView(
    on_select_product: callable,
    on_toggle_favorite: callable,
    on_add_to_cart: callable,
    favorites_list: list = None,
    initial_category_filter: str = None,
    window_width: float = 400.0
) -> ft.Control:
    favorites_set = set(favorites_list or [])

    # Local filter state variables
    search_query = ft.Ref[str]()
    selected_category = ft.Ref[str]()
    selected_color = ft.Ref[str]()
    sort_option = ft.Ref[str]()

    search_query.current = ""
    selected_category.current = initial_category_filter or "Todas"
    selected_color.current = "Todos"
    sort_option.current = "Destacados"

    grid_container = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)

    # Categories filter chips
    categories = ["Todas", "Algodón", "Lino", "Seda", "Denim"]
    colors = ["Todos", "Blanco", "Negro", "Rojo", "Azul", "Beige", "Verde"]
    sort_choices = ["Destacados", "Precio: menor a mayor", "Precio: mayor a menor", "Nombre A-Z"]

    def apply_filters():
        filtered = list(INITIAL_PRODUCTS)

        # 1. Search Query
        q = search_query.current.lower().strip()
        if q:
            filtered = [
                p for p in filtered
                if q in p.name.lower() or q in p.quality.lower() or q in p.color.lower() or q in p.description.lower()
            ]

        # 2. Category / Quality
        cat = selected_category.current
        if cat and cat != "Todas":
            filtered = [p for p in filtered if p.category.lower() == cat.lower()]

        # 3. Color
        col = selected_color.current
        if col and col != "Todos":
            filtered = [p for p in filtered if p.color.lower() == col.lower()]

        # 4. Sorting
        s = sort_option.current
        if s == "Precio: menor a mayor":
            filtered.sort(key=lambda x: x.price_per_meter)
        elif s == "Precio: mayor a menor":
            filtered.sort(key=lambda x: x.price_per_meter, reverse=True)
        elif s == "Nombre A-Z":
            filtered.sort(key=lambda x: x.name)

        # Render Responsive Grid
        if not filtered:
            grid_container.controls = [
                EmptyState(
                    icon=ft.Icons.SEARCH_OFF,
                    title="Sin resultados",
                    subtitle="No encontramos telas con los filtros seleccionados."
                )
            ]
        else:
            # Responsive Column Count Determination
            if window_width >= 1025:
                cols = 4
            elif window_width >= 768:
                cols = 3
            else:
                cols = 2

            cards = [
                ProductCard(
                    product=p,
                    is_favorite=p.id in favorites_set,
                    on_click=on_select_product,
                    on_toggle_favorite=on_toggle_favorite,
                    on_add_to_cart=on_add_to_cart
                )
                for p in filtered
            ]

            # Build rows for grid
            rows = []
            for i in range(0, len(cards), cols):
                chunk = cards[i:i + cols]
                row_controls = [ft.Container(content=c, expand=True) for c in chunk]
                while len(row_controls) < cols:
                    row_controls.append(ft.Container(expand=True))
                rows.append(ft.Row(controls=row_controls, spacing=12, alignment=ft.MainAxisAlignment.START))

            grid_container.controls = [
                ft.Column(controls=rows, spacing=12, expand=True)
            ]

        if grid_container.page:
            grid_container.update()

    def on_search_change(val: str):
        search_query.current = val
        apply_filters()

    def on_category_click(cat_name: str):
        selected_category.current = cat_name
        update_filter_chips()
        apply_filters()

    def on_color_click(col_name: str):
        selected_color.current = col_name
        update_color_chips()
        apply_filters()

    # Category Chips Row
    cat_chips_row = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=8)
    color_chips_row = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=8)

    def update_filter_chips():
        cat_chips_row.controls = []
        for cat in categories:
            is_active = (selected_category.current == cat)
            chip = ft.Container(
                content=ft.Text(
                    cat,
                    size=13,
                    weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.NORMAL,
                    color=WHITE_SURFACE if is_active else TEXT_PRIMARY,
                    font_family="Poppins"
                ),
                bgcolor=PRIMARY_OLIVE if is_active else WHITE_SURFACE,
                border=ft.Border.all(1, PRIMARY_OLIVE if is_active else BORDER_LIGHT),
                border_radius=ft.BorderRadius.all(20),
                padding=ft.Padding.symmetric(horizontal=14, vertical=6),
                on_click=lambda e, c=cat: on_category_click(c),
                ink=True
            )
            cat_chips_row.controls.append(chip)
        if cat_chips_row.page:
            cat_chips_row.update()

    def update_color_chips():
        color_chips_row.controls = []
        for col in colors:
            is_active = (selected_color.current == col)
            chip = ft.Container(
                content=ft.Text(
                    col,
                    size=12,
                    weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.NORMAL,
                    color=WHITE_SURFACE if is_active else TEXT_PRIMARY,
                    font_family="Poppins"
                ),
                bgcolor=PRIMARY_OLIVE if is_active else WHITE_SURFACE,
                border=ft.Border.all(1, PRIMARY_OLIVE if is_active else BORDER_LIGHT),
                border_radius=ft.BorderRadius.all(20),
                padding=ft.Padding.symmetric(horizontal=12, vertical=5),
                on_click=lambda e, c=col: on_color_click(c),
                ink=True
            )
            color_chips_row.controls.append(chip)
        if color_chips_row.page:
            color_chips_row.update()

    update_filter_chips()
    update_color_chips()

    # Sort Dropdown
    sort_dropdown = ft.Dropdown(
        value=sort_option.current,
        options=[ft.dropdown.Option(opt) for opt in sort_choices],
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        content_padding=ft.Padding.symmetric(horizontal=12, vertical=4),
        text_size=13,
        bgcolor=WHITE_SURFACE,
        width=200,
        on_change=lambda e: (setattr(sort_option, 'current', e.control.value), apply_filters())
    )

    # Header controls row
    controls_bar = ft.Column(
        controls=[
            SearchBar(on_change=on_search_change, placeholder="Buscar telas por nombre, calidad o color..."),
            ft.Row(
                controls=[
                    ft.Column(
                        controls=[
                            secondary_text("Categoría:"),
                            cat_chips_row
                        ],
                        spacing=4,
                        expand=True
                    )
                ]
            ),
            ft.Row(
                controls=[
                    ft.Column(
                        controls=[
                            secondary_text("Color:"),
                            color_chips_row
                        ],
                        spacing=4,
                        expand=True
                    ),
                    ft.Column(
                        controls=[
                            secondary_text("Ordenar por:"),
                            sort_dropdown
                        ],
                        spacing=4
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            ft.Divider(height=1, color=BORDER_LIGHT)
        ],
        spacing=8
    )

    # Initial apply
    apply_filters()

    return ft.Container(
        content=ft.Column(
            controls=[
                controls_bar,
                grid_container
            ],
            expand=True,
            spacing=12
        ),
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
