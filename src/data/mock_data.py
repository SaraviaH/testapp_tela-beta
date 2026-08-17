"""
Initial Mock Data for Tela Boutique
"""
import os
from src.models.product import Product
from src.models.category import Category
from src.models.user import User

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "images"))

def get_asset_path(filename: str) -> str:
    return os.path.join(ASSETS_DIR, filename)

INITIAL_CATEGORIES = [
    Category(id="algodon", name="Algodón", image_path=get_asset_path("algodon_blanco.png"), item_count=4),
    Category(id="lino", name="Lino", image_path=get_asset_path("lino_beige.png"), item_count=3),
    Category(id="seda", name="Seda", image_path=get_asset_path("seda_blanco.png"), item_count=3),
    Category(id="denim", name="Denim", image_path=get_asset_path("denim_azul.png"), item_count=2),
]

INITIAL_PRODUCTS = [
    # Algodón
    Product(
        id="prod-1",
        name="Algodón Premium Blanco",
        category="Algodón",
        quality="Algodón Premium",
        color="Blanco",
        color_hex="#FFFFFF",
        price_per_meter=18.00,
        stock=45,
        width="1.50 m",
        description="Tela de algodón 100% orgánico de textura suave, fresca e hipoalergénica. Ideal para confeccionar camisas, vestidos de verano, sábanas y prendas infantiles de alta calidad.",
        image_path=get_asset_path("algodon_blanco.png"),
        is_available=True,
        is_featured=True,
        is_new=False,
        sales_count=120
    ),
    Product(
        id="prod-2",
        name="Algodón Premium Negro",
        category="Algodón",
        quality="Algodón Premium",
        color="Negro",
        color_hex="#252525",
        price_per_meter=20.00,
        stock=30,
        width="1.50 m",
        description="Algodón teñido de negro profundo e intenso con excelente fijación de color. Muy resistente al lavado, perfecto para blusas elegantes, pantalones ligeros y accesorios.",
        image_path=get_asset_path("algodon_negro.png"),
        is_available=True,
        is_featured=False,
        is_new=True,
        sales_count=85
    ),
    Product(
        id="prod-3",
        name="Algodón Premium Rojo",
        category="Algodón",
        quality="Algodón Premium",
        color="Rojo",
        color_hex="#B83232",
        price_per_meter=19.50,
        stock=25,
        width="1.50 m",
        description="Algodón de tono rojo rubí vibrante con cuerpo ligero y caída natural. Excelente densidad de hilo que evita transparencias.",
        image_path=get_asset_path("algodon_rojo.png"),
        is_available=True,
        is_featured=False,
        is_new=False,
        sales_count=60
    ),
    Product(
        id="prod-4",
        name="Algodón Premium Azul",
        category="Algodón",
        quality="Algodón Premium",
        color="Azul",
        color_hex="#2B436E",
        price_per_meter=21.00,
        stock=50,
        width="1.50 m",
        description="Algodón azul marino clásico de acabado suave y uniforme. Muy demandado para confección boutique y prendas ejecutivas de corte casual.",
        image_path=get_asset_path("algodon_azul.png"),
        is_available=True,
        is_featured=True,
        is_new=False,
        sales_count=95
    ),

    # Lino
    Product(
        id="prod-5",
        name="Lino Natural Beige",
        category="Lino",
        quality="Lino Natural",
        color="Beige",
        color_hex="#E7D8BC",
        price_per_meter=22.00,
        stock=35,
        width="1.45 m",
        description="Tela de lino puro de textura rústica y tacto sumamente suave. Altamente transpirable, ideal para vestidos playeros, sacos casuales y mantelería fina.",
        image_path=get_asset_path("lino_beige.png"),
        is_available=True,
        is_featured=True,
        is_new=False,
        sales_count=140
    ),
    Product(
        id="prod-6",
        name="Lino Natural Verde",
        category="Lino",
        quality="Lino Natural",
        color="Verde",
        color_hex="#4F5B36",
        price_per_meter=24.00,
        stock=20,
        width="1.45 m",
        description="Lino natural en hermoso verde oliva. Caída fluida y acabado sofisticado característico de las fibras vegetales de alta gama.",
        image_path=get_asset_path("lino_verde.png"),
        is_available=True,
        is_featured=False,
        is_new=True,
        sales_count=70
    ),
    Product(
        id="prod-7",
        name="Lino Natural Azul",
        category="Lino",
        quality="Lino Natural",
        color="Azul",
        color_hex="#6482A0",
        price_per_meter=23.50,
        stock=18,
        width="1.45 m",
        description="Lino azul cielo de tejido medio con matices naturales. Perfecto para prendas frescas de verano y proyectos de decoración escandinava.",
        image_path=get_asset_path("lino_azul.png"),
        is_available=True,
        is_featured=False,
        is_new=False,
        sales_count=45
    ),

    # Seda
    Product(
        id="prod-8",
        name="Seda Premium Blanco",
        category="Seda",
        quality="Seda Premium",
        color="Blanco",
        color_hex="#FFFFFF",
        price_per_meter=35.00,
        stock=15,
        width="1.40 m",
        description="Seda satinada pura de brillo deslumbrante y caída vaporosa. Ideal para vestidos de noche, lencería de lujo y blusas de alta costura.",
        image_path=get_asset_path("seda_blanco.png"),
        is_available=True,
        is_featured=True,
        is_new=True,
        sales_count=110
    ),
    Product(
        id="prod-9",
        name="Seda Premium Negro",
        category="Seda",
        quality="Seda Premium",
        color="Negro",
        color_hex="#252525",
        price_per_meter=38.00,
        stock=12,
        width="1.40 m",
        description="Seda satinada negra de máxima distinción y reflejos sutiles. Tacto ultra sedoso inolvidable al primer contacto.",
        image_path=get_asset_path("seda_negro.png"),
        is_available=True,
        is_featured=False,
        is_new=False,
        sales_count=80
    ),
    Product(
        id="prod-10",
        name="Seda Premium Rojo",
        category="Seda",
        quality="Seda Premium",
        color="Rojo",
        color_hex="#AF1E28",
        price_per_meter=36.50,
        stock=10,
        width="1.40 m",
        description="Seda carmesí de brillo intenso y presencia imponente. Aporta drama y elegancia a cualquier creación de moda.",
        image_path=get_asset_path("seda_rojo.png"),
        is_available=True,
        is_featured=False,
        is_new=False,
        sales_count=65
    ),

    # Denim
    Product(
        id="prod-11",
        name="Denim Azul",
        category="Denim",
        quality="Denim Resistent",
        color="Azul",
        color_hex="#2D4B7D",
        price_per_meter=26.00,
        stock=60,
        width="1.60 m",
        description="Mezclilla/denim de algodón pesado de 12 oz. Trama resistente e índigo profundo, ideal para jeans, casacas y bolsos artesanales.",
        image_path=get_asset_path("denim_azul.png"),
        is_available=True,
        is_featured=False,
        is_new=False,
        sales_count=130
    ),
    Product(
        id="prod-12",
        name="Denim Negro",
        category="Denim",
        quality="Denim Resistent",
        color="Negro",
        color_hex="#282A2D",
        price_per_meter=28.00,
        stock=40,
        width="1.60 m",
        description="Mezclilla negra washed con ligera elasticidad. Durabilidad excepcional para confección urbana contemporánea.",
        image_path=get_asset_path("denim_negro.png"),
        is_available=True,
        is_featured=False,
        is_new=True,
        sales_count=90
    ),
]

DEMO_USER = User(
    email="juan.diaz@email.com",
    name="Juan Díaz",
    phone="987 654 321",
    address="Av. Las Flores 450, Miraflores, Lima",
    avatar_initials="JD",
    favorites=["prod-1", "prod-5", "prod-8"]
)
