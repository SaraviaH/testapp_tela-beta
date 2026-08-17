"""
Home View Component
"""
import os
import flet as ft
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_large, heading_medium, secondary_text, body_text
from src.components.primary_button import PrimaryButton
from src.components.product_card import ProductCard
from src.components.category_card import CategoryCard
from src.data.mock_data import INITIAL_CATEGORIES, INITIAL_PRODUCTS

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "images"))

def HomeView(
    on_navigate_catalog: callable,
    on_select_category: callable,
    on_select_product: callable,
    on_toggle_favorite: callable,
    on_add_to_cart: callable,
    favorites_list: list = None
) -> ft.Control:
    favorites_set = set(favorites_list or [])

    banner_img_path = os.path.join(ASSETS_DIR, "banner_telas.png")

    # Hero Banner
    banner_content = ft.Container(
        content=ft.Stack(
            controls=[
                ft.Image(
                    src=banner_img_path,
                    height=200,
                    width=float("inf"),
                    fit=ft.BoxFit.COVER,
                    border_radius=ft.BorderRadius.all(16)
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "Descubre telas de alta calidad",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=WHITE_SURFACE,
                                font_family="Poppins"
                            ),
                            ft.Text(
                                "Texturas que inspiran creaciones únicas",
                                size=13,
                                color="#E8E5DE",
                                font_family="Poppins"
                            ),
                            ft.Container(height=8),
                            PrimaryButton(
                                text="Ver catálogo",
                                on_click=lambda e: on_navigate_catalog(),
                                height=38
                            )
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=4
                    ),
                    padding=ft.Padding.all(20),
                    alignment=ft.Alignment.CENTER_LEFT,
                    top=0,
                    left=0,
                    bottom=0,
                    right=0,
                    bgcolor=ft.Colors.with_opacity(0.35, "#000000"),
                    border_radius=ft.BorderRadius.all(16)
                )
            ]
        ),
        margin=ft.Margin.only(bottom=20)
    )

    # Categories Row
    cat_cards = [
        CategoryCard(
            category=cat,
            on_click=lambda c: on_select_category(c.name)
        )
        for cat in INITIAL_CATEGORIES
    ]
    categories_row = ft.Row(
        controls=cat_cards,
        scroll=ft.ScrollMode.AUTO,
        alignment=ft.MainAxisAlignment.START,
        spacing=12
    )

    # Section Headers
    def create_section_header(title: str, on_view_all: callable):
        return ft.Row(
            controls=[
                heading_medium(title),
                ft.TextButton(
                    content="Ver todas",
                    style=ft.ButtonStyle(color=PRIMARY_OLIVE),
                    on_click=lambda e: on_view_all()
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        )

    # Featured Products
    featured_prods = [p for p in INITIAL_PRODUCTS if p.is_featured]
    featured_cards = [
        ft.Container(
            content=ProductCard(
                product=p,
                is_favorite=p.id in favorites_set,
                on_click=on_select_product,
                on_toggle_favorite=on_toggle_favorite,
                on_add_to_cart=on_add_to_cart
            ),
            width=200
        )
        for p in featured_prods
    ]

    # New Products
    new_prods = [p for p in INITIAL_PRODUCTS if p.is_new]
    new_cards = [
        ft.Container(
            content=ProductCard(
                product=p,
                is_favorite=p.id in favorites_set,
                on_click=on_select_product,
                on_toggle_favorite=on_toggle_favorite,
                on_add_to_cart=on_add_to_cart
            ),
            width=200
        )
        for p in new_prods
    ]

    # Best Sellers
    best_sellers = sorted(INITIAL_PRODUCTS, key=lambda x: x.sales_count, reverse=True)[:4]
    best_seller_cards = [
        ft.Container(
            content=ProductCard(
                product=p,
                is_favorite=p.id in favorites_set,
                on_click=on_select_product,
                on_toggle_favorite=on_toggle_favorite,
                on_add_to_cart=on_add_to_cart
            ),
            width=200
        )
        for p in best_sellers
    ]

    content_scroll = ft.Column(
        controls=[
            banner_content,

            # Categories Section
            create_section_header("Categorías", on_navigate_catalog),
            ft.Container(height=4),
            categories_row,
            ft.Container(height=24),

            # Destacados Section
            create_section_header("Productos destacados", on_navigate_catalog),
            ft.Container(height=8),
            ft.Row(controls=featured_cards, scroll=ft.ScrollMode.AUTO, spacing=12),
            ft.Container(height=24),

            # Nuevos productos Section
            create_section_header("Nuevos productos", on_navigate_catalog),
            ft.Container(height=8),
            ft.Row(controls=new_cards, scroll=ft.ScrollMode.AUTO, spacing=12),
            ft.Container(height=24),

            # Más vendidos Section
            create_section_header("Más vendidos", on_navigate_catalog),
            ft.Container(height=8),
            ft.Row(controls=best_seller_cards, scroll=ft.ScrollMode.AUTO, spacing=12),
            ft.Container(height=24),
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
