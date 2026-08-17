"""
Checkout View Component
"""
import flet as ft
from datetime import datetime
from typing import List
from src.models.cart_item import CartItem
from src.models.order import Order
from src.models.user import User
from src.utils.colors import (
    PRIMARY_OLIVE, DARK_OLIVE, BEIGE, CREAM_BG, WHITE_SURFACE,
    TEXT_PRIMARY, TEXT_SECONDARY, BORDER_LIGHT
)
from src.utils.styles import heading_medium, secondary_text, body_text, price_text, RADIUS_MD, SHADOW_SOFT
from src.utils.formatters import format_price, format_price_per_meter, format_date
from src.components.primary_button import PrimaryButton
from src.services.storage_service import storage

def CheckoutView(
    cart_items: List[CartItem],
    user: User,
    on_order_confirmed: callable,
    on_back: callable
) -> ft.Control:
    subtotal = sum(item.subtotal for item in cart_items)
    shipping = 8.00
    total = subtotal + shipping

    # Customer info fields
    name_field = ft.TextField(
        value=user.name if user else "Juan Díaz",
        label="Nombre completo",
        prefix_icon=ft.Icons.PERSON_OUTLINED,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    phone_field = ft.TextField(
        value=user.phone if user and user.phone else "987 654 321",
        label="Teléfono de contacto",
        prefix_icon=ft.Icons.PHONE_OUTLINED,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    address_field = ft.TextField(
        value=user.address if user and user.address else "Av. Las Flores 450, Miraflores, Lima",
        label="Dirección de entrega",
        prefix_icon=ft.Icons.LOCATION_ON_OUTLINED,
        border_color=BORDER_LIGHT,
        focused_border_color=PRIMARY_OLIVE,
        border_radius=12,
        text_size=14,
        cursor_color=PRIMARY_OLIVE,
        bgcolor=WHITE_SURFACE
    )

    # Payment method selection radio group
    payment_radio = ft.RadioGroup(
        value="Transferencia bancaria",
        content=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Radio(
                        value="Transferencia bancaria",
                        label="Transferencia bancaria (BCP / BBVA / Interbank)",
                        fill_color=PRIMARY_OLIVE
                    ),
                    padding=ft.Padding.all(8)
                ),
                ft.Container(
                    content=ft.Radio(
                        value="Yape",
                        label="Yape (Banca móvil instantánea)",
                        fill_color=PRIMARY_OLIVE
                    ),
                    padding=ft.Padding.all(8)
                ),
                ft.Container(
                    content=ft.Radio(
                        value="Plin",
                        label="Plin (Transferencia sin comisiones)",
                        fill_color=PRIMARY_OLIVE
                    ),
                    padding=ft.Padding.all(8)
                ),
            ],
            spacing=0
        )
    )

    error_text = ft.Text("", color="red", size=13, visible=False, font_family="Poppins")

    def handle_confirm_order(e):
        name = name_field.value.strip()
        phone = phone_field.value.strip()
        addr = address_field.value.strip()

        if not name or not phone or not addr:
            error_text.value = "Por favor completa todos los datos de entrega."
            error_text.visible = True
            error_text.update()
            return

        error_text.visible = False

        # Generate unique order number
        order_seq = len(storage.get_orders()) + 1
        order_num = f"#TB-2024-{order_seq:04d}"

        new_order = Order(
            order_number=order_num,
            date_str=format_date(datetime.now()),
            items=cart_items,
            subtotal=subtotal,
            shipping_cost=shipping,
            total=total,
            customer_name=name,
            customer_phone=phone,
            delivery_address=addr,
            payment_method=payment_radio.value,
            status="Confirmado"
        )

        storage.add_order(new_order)
        on_order_confirmed(new_order)

    # Products summary list
    summary_items_rows = []
    for item in cart_items:
        row = ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        body_text(f"{item.product.name}"),
                        secondary_text(f"{item.meters} m x {format_price_per_meter(item.product.price_per_meter)}")
                    ],
                    spacing=0
                ),
                price_text(format_price(item.subtotal))
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )
        summary_items_rows.append(row)

    products_card = ft.Container(
        content=ft.Column(
            controls=[
                heading_medium("Resumen de compra"),
                ft.Container(height=4),
                ft.Column(controls=summary_items_rows, spacing=8),
                ft.Divider(height=1, color=BORDER_LIGHT),
                ft.Row(controls=[secondary_text("Subtotal"), body_text(format_price(subtotal))], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[secondary_text("Envío"), body_text(format_price(shipping))], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row(controls=[heading_medium("Total"), ft.Text(format_price(total), size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_OLIVE, font_family="Poppins")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ],
            spacing=8
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    delivery_card = ft.Container(
        content=ft.Column(
            controls=[
                heading_medium("Datos de entrega"),
                name_field,
                phone_field,
                address_field,
            ],
            spacing=10
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    payment_card = ft.Container(
        content=ft.Column(
            controls=[
                heading_medium("Método de pago"),
                payment_radio
            ],
            spacing=8
        ),
        padding=ft.Padding.all(16),
        bgcolor=WHITE_SURFACE,
        border_radius=RADIUS_MD,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=SHADOW_SOFT
    )

    content_scroll = ft.Column(
        controls=[
            products_card,
            delivery_card,
            payment_card,
            error_text,
            ft.Container(height=8),
            PrimaryButton(
                text="Confirmar pedido",
                icon=ft.Icons.CHECK_CIRCLE,
                on_click=handle_confirm_order,
                expand=True,
                height=50
            ),
            ft.Container(height=24)
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=16,
        expand=True
    )

    return ft.Container(
        content=content_scroll,
        bgcolor=CREAM_BG,
        padding=ft.Padding.all(16),
        expand=True
    )
