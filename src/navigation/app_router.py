"""
Central App Router & Navigation Controller
"""
import flet as ft
from typing import List, Optional
from src.models.product import Product
from src.models.cart_item import CartItem
from src.models.order import Order
from src.models.user import User
from src.utils.colors import CREAM_BG, WHITE_SURFACE, PRIMARY_OLIVE
from src.services.storage_service import storage
from src.components.bottom_navigation import BottomNavigation
from src.components.sidebar_navigation import SidebarNavigation
from src.components.app_header import AppHeader

from src.views.login_view import LoginView
from src.views.register_view import RegisterView
from src.views.home_view import HomeView
from src.views.catalog_view import CatalogView
from src.views.product_detail_view import ProductDetailView
from src.views.cart_view import CartView
from src.views.checkout_view import CheckoutView
from src.views.order_success_view import OrderSuccessView
from src.views.orders_view import OrdersView
from src.views.order_detail_view import OrderDetailView
from src.views.profile_view import ProfileView
from src.views.favorites_view import FavoritesView

class AppRouter:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Tela Boutique - Tienda de Telas"
        self.page.bgcolor = CREAM_BG
        self.page.padding = 0
        self.page.spacing = 0

        # Load persisted initial state
        self.user = storage.get_current_user()
        self.cart_items: List[CartItem] = storage.get_cart()
        self.favorites: List[str] = storage.get_favorites()
        self.orders: List[Order] = storage.get_orders()

        # View State
        self.current_route = "login" if not self.user else "home"
        self.active_tab_index = 0
        self.selected_product: Optional[Product] = None
        self.selected_order: Optional[Order] = None
        self.category_filter: Optional[str] = None
        self.recent_completed_order: Optional[Order] = None

        # Listen to window resize events for responsiveness
        self.page.on_resize = self._on_window_resize

        self.main_container = ft.Container(expand=True)
        self.render()

    def _on_window_resize(self, e):
        self.render()

    def set_route(self, route: str, tab_index: int = None):
        self.current_route = route
        if tab_index is not None:
            self.active_tab_index = tab_index
        self.render()

    # Favorites Toggle
    def toggle_favorite(self, product: Product):
        if product.id in self.favorites:
            self.favorites.remove(product.id)
        else:
            self.favorites.append(product.id)
        storage.save_favorites(self.favorites)
        self.render()

    # Cart Operations
    def add_to_cart(self, product: Product, meters: int = 1):
        for item in self.cart_items:
            if item.product.id == product.id:
                item.meters = min(product.stock, item.meters + meters)
                storage.save_cart(self.cart_items)
                self.render()
                self._show_snack(f"Se actualizaron {item.meters} m de '{product.name}' en el carrito.")
                return

        new_item = CartItem(product=product, meters=meters)
        self.cart_items.append(new_item)
        storage.save_cart(self.cart_items)
        self.render()
        self._show_snack(f"Se agregaron {meters} m de '{product.name}' al carrito.")

    def update_cart_quantity(self, product_id: str, meters: int):
        for item in self.cart_items:
            if item.product.id == product_id:
                item.meters = meters
                break
        storage.save_cart(self.cart_items)
        self.render()

    def remove_cart_item(self, product_id: str):
        self.cart_items = [item for item in self.cart_items if item.product.id != product_id]
        storage.save_cart(self.cart_items)
        self.render()
        self._show_snack("Producto eliminado del carrito.")

    def _show_snack(self, message: str):
        snack = ft.SnackBar(
            content=ft.Text(message, color=WHITE_SURFACE, font_family="Poppins"),
            bgcolor=PRIMARY_OLIVE,
            duration=2500
        )
        self.page.overlay.clear()
        self.page.overlay.append(snack)
        snack.open = True
        self.page.update()

    # Bottom Nav Tab Click Handler
    def on_tab_selected(self, index: int):
        self.active_tab_index = index
        routes = ["home", "catalog", "cart", "orders", "profile"]
        self.current_route = routes[index]
        self.render()

    # Render Screen Layout
    def render(self):
        self.page.controls.clear()

        # Update cart & orders counts from storage
        self.cart_items = storage.get_cart()
        self.favorites = storage.get_favorites()
        self.orders = storage.get_orders()
        cart_total_count = sum(item.meters for item in self.cart_items)

        window_width = self.page.width or 400.0
        is_desktop = window_width >= 1025

        # Render Active View
        view_content = None
        header_title = "Tela Boutique"
        show_header = True

        if self.current_route == "login":
            show_header = False
            view_content = LoginView(
                on_login_success=lambda u: (setattr(self, 'user', u), self.set_route("home", 0)),
                on_navigate_register=lambda: self.set_route("register")
            )
        elif self.current_route == "register":
            show_header = False
            view_content = RegisterView(
                on_register_success=lambda u: (setattr(self, 'user', u), self.set_route("home", 0)),
                on_navigate_login=lambda: self.set_route("login")
            )
        elif self.current_route == "home":
            header_title = "Inicio"
            view_content = HomeView(
                on_navigate_catalog=lambda: self.set_route("catalog", 1),
                on_select_category=lambda cat: (setattr(self, 'category_filter', cat), self.set_route("catalog", 1)),
                on_select_product=lambda p: (setattr(self, 'selected_product', p), self.set_route("product_detail")),
                on_toggle_favorite=self.toggle_favorite,
                on_add_to_cart=self.add_to_cart,
                favorites_list=self.favorites
            )
        elif self.current_route == "catalog":
            header_title = "Catálogo"
            view_content = CatalogView(
                on_select_product=lambda p: (setattr(self, 'selected_product', p), self.set_route("product_detail")),
                on_toggle_favorite=self.toggle_favorite,
                on_add_to_cart=self.add_to_cart,
                favorites_list=self.favorites,
                initial_category_filter=self.category_filter,
                window_width=window_width
            )
        elif self.current_route == "product_detail":
            show_header = False
            if not self.selected_product:
                self.selected_product = storage.get_cart()[0].product if self.cart_items else None
            view_content = ProductDetailView(
                product=self.selected_product,
                is_favorite=self.selected_product.id in self.favorites if self.selected_product else False,
                on_toggle_favorite=self.toggle_favorite,
                on_add_to_cart=self.add_to_cart,
                on_back=lambda: self.set_route("catalog", 1)
            )
        elif self.current_route == "cart":
            header_title = "Carrito de Compras"
            view_content = CartView(
                cart_items=self.cart_items,
                on_update_quantity=self.update_cart_quantity,
                on_remove_item=self.remove_cart_item,
                on_navigate_checkout=lambda: self.set_route("checkout"),
                on_navigate_catalog=lambda: self.set_route("catalog", 1)
            )
        elif self.current_route == "checkout":
            header_title = "Checkout - Resumen"
            view_content = CheckoutView(
                cart_items=self.cart_items,
                user=self.user,
                on_order_confirmed=lambda o: (setattr(self, 'recent_completed_order', o), self.set_route("order_success")),
                on_back=lambda: self.set_route("cart", 2)
            )
        elif self.current_route == "order_success":
            show_header = False
            view_content = OrderSuccessView(
                order=self.recent_completed_order or self.orders[0],
                on_view_orders=lambda: self.set_route("orders", 3),
                on_continue_shopping=lambda: self.set_route("home", 0)
            )
        elif self.current_route == "orders":
            header_title = "Mis Pedidos"
            view_content = OrdersView(
                orders=self.orders,
                on_select_order=lambda o: (setattr(self, 'selected_order', o), self.set_route("order_detail")),
                on_navigate_catalog=lambda: self.set_route("catalog", 1)
            )
        elif self.current_route == "order_detail":
            show_header = False
            view_content = OrderDetailView(
                order=self.selected_order or (self.orders[0] if self.orders else None),
                on_back=lambda: self.set_route("orders", 3)
            )
        elif self.current_route == "profile":
            header_title = "Mi Perfil"
            view_content = ProfileView(
                user=self.user,
                on_navigate_orders=lambda: self.set_route("orders", 3),
                on_navigate_favorites=lambda: self.set_route("favorites"),
                on_logout=lambda: (storage.set_current_user(None), setattr(self, 'user', None), self.set_route("login"))
            )
        elif self.current_route == "favorites":
            header_title = "Mis Favoritos"
            view_content = FavoritesView(
                favorites_ids=self.favorites,
                on_select_product=lambda p: (setattr(self, 'selected_product', p), self.set_route("product_detail")),
                on_toggle_favorite=self.toggle_favorite,
                on_add_to_cart=self.add_to_cart,
                on_navigate_catalog=lambda: self.set_route("catalog", 1)
            )

        # Assemble Master Layout
        if not show_header:
            main_body = view_content
        else:
            top_header = AppHeader(
                title=header_title,
                show_cart=True,
                cart_count=cart_total_count,
                on_cart_click=lambda: self.set_route("cart", 2)
            )
            main_body = ft.Column(
                controls=[
                    top_header,
                    ft.Container(content=view_content, expand=True)
                ],
                spacing=0,
                expand=True
            )

        if not self.user or self.current_route in ["login", "register"]:
            # Clean auth layout without navigation bars
            self.page.add(ft.Container(content=view_content, expand=True, bgcolor=CREAM_BG))
        elif is_desktop:
            # Desktop layout: Sidebar on left + main content on right
            sidebar = SidebarNavigation(
                selected_index=self.active_tab_index,
                on_change=self.on_tab_selected,
                cart_count=cart_total_count
            )
            layout_row = ft.Row(
                controls=[
                    sidebar,
                    ft.Container(content=main_body, expand=True)
                ],
                spacing=0,
                expand=True
            )
            self.page.add(layout_row)
        else:
            # Mobile layout: Top Header + Content + Bottom Navigation Bar
            bottom_nav = BottomNavigation(
                selected_index=self.active_tab_index,
                on_change=self.on_tab_selected,
                cart_count=cart_total_count
            )
            layout_col = ft.Column(
                controls=[
                    ft.Container(content=main_body, expand=True),
                    bottom_nav
                ],
                spacing=0,
                expand=True
            )
            self.page.add(layout_col)

        self.page.update()
