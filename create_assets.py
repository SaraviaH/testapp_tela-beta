import os
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "src", "assets", "images")
os.makedirs(ASSETS_DIR, exist_ok=True)

def generate_fabric_texture(filename, base_color, texture_type="cotton", width=600, height=450):
    img = Image.new("RGB", (width, height), base_color)
    draw = ImageDraw.Draw(img)
    
    r0, g0, b0 = base_color
    
    # 1. Add fabric folds / lighting gradients
    for y in range(height):
        # Create subtle smooth undulating folds
        wave1 = math.sin(y * 0.015 + 0.5) * 15
        wave2 = math.cos(y * 0.03) * 8
        for x in range(width):
            wave_x = math.sin(x * 0.01 + y * 0.005) * 20
            light = wave1 + wave2 + wave_x
            
            # Apply texture patterns
            if texture_type == "cotton":
                # Fine grid weave
                grain = ((x % 3 == 0) - (y % 3 == 0)) * 6
            elif texture_type == "linen":
                # Coarse slub weave
                slub_x = (x * 17 + y * 31) % 7
                slub_y = (y * 23 + x * 13) % 7
                grain = (slub_x - slub_y) * 4
            elif texture_type == "silk":
                # Smooth sheen highlights
                sheen = math.pow(math.sin((x + y) * 0.02), 4) * 35
                grain = sheen - 10
            elif texture_type == "denim":
                # Diagonal twill line pattern
                twill = ((x + y) % 4 < 2) * 16 - 8
                grain = twill
            else:
                grain = 0

            r = max(0, min(255, int(r0 + light + grain)))
            g = max(0, min(255, int(g0 + light + grain)))
            b = max(0, min(255, int(b0 + light + grain)))
            img.putpixel((x, y), (r, g, b))

    # Apply light blur to integrate texture smoothly
    if texture_type == "silk":
        img = img.filter(ImageFilter.SMOOTH_MORE)
    else:
        img = img.filter(ImageFilter.SMOOTH)

    # 2. Add realistic subtle shadow vignette on edges
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    
    # Draw soft fold shadows
    for i in range(3):
        fx = width * (0.25 + i * 0.3)
        odraw.line([(fx, 0), (fx + 40, height)], fill=(0, 0, 0, 15), width=30)

    img = Image.alpha_composite(img.convert("RGBA"), overlay)
    
    filepath = os.path.join(ASSETS_DIR, filename)
    img.convert("RGB").save(filepath, "PNG", quality=95)
    print(f"Generated {filepath}")

def generate_banner():
    width, height = 900, 450
    img = Image.new("RGB", (width, height), (79, 91, 54))  # #4F5B36 Olive
    draw = ImageDraw.Draw(img)

    # Draw luxury background folds
    for x in range(width):
        for y in range(height):
            v1 = math.sin(x * 0.008 + y * 0.005) * 25
            v2 = math.cos(y * 0.012) * 15
            r = max(0, min(255, int(79 + v1 + v2)))
            g = max(0, min(255, int(91 + v1 + v2)))
            b = max(0, min(255, int(54 + v1 + v2)))
            img.putpixel((x, y), (r, g, b))

    img = img.filter(ImageFilter.SMOOTH_MORE)
    
    # Add dark vignette overlay on left for text contrast
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for x in range(int(width * 0.6)):
        alpha = int((1.0 - (x / (width * 0.6))) * 120)
        odraw.line([(x, 0), (x, height)], fill=(37, 37, 37, alpha))
        
    img = Image.alpha_composite(img.convert("RGBA"), overlay)
    
    filepath = os.path.join(ASSETS_DIR, "banner_telas.png")
    img.convert("RGB").save(filepath, "PNG", quality=95)
    print(f"Generated {filepath}")

def generate_logo():
    width, height = 300, 300
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Draw stylized bolt of fabric roll icon
    olive = (79, 91, 54, 255)
    dark_olive = (62, 72, 42, 255)
    beige = (231, 216, 188, 255)

    # Fabric roll oval
    draw.ellipse([80, 70, 220, 150], outline=olive, width=8, fill=beige)
    draw.ellipse([110, 85, 190, 135], outline=dark_olive, width=6, fill=(248, 245, 237, 255))
    
    # Draped fabric curve extending down
    points = [(80, 110), (50, 210), (160, 230), (220, 110)]
    draw.polygon(points, fill=olive)
    draw.line([(50, 210), (160, 230)], fill=dark_olive, width=8)

    filepath = os.path.join(ASSETS_DIR, "logo_tela_boutique.png")
    img.save(filepath, "PNG")
    print(f"Generated {filepath}")

if __name__ == "__main__":
    fabrics = [
        ("algodon_blanco.png", (245, 245, 242), "cotton"),
        ("algodon_negro.png", (35, 35, 38), "cotton"),
        ("algodon_rojo.png", (180, 40, 45), "cotton"),
        ("algodon_azul.png", (35, 55, 100), "cotton"),
        
        ("lino_beige.png", (225, 212, 188), "linen"),
        ("lino_verde.png", (110, 125, 85), "linen"),
        ("lino_azul.png", (100, 130, 160), "linen"),
        
        ("seda_blanco.png", (250, 250, 248), "silk"),
        ("seda_negro.png", (28, 28, 30), "silk"),
        ("seda_rojo.png", (175, 30, 40), "silk"),
        
        ("denim_azul.png", (45, 75, 125), "denim"),
        ("denim_negro.png", (40, 42, 45), "denim"),
    ]
    
    for filename, rgb, text_type in fabrics:
        generate_fabric_texture(filename, rgb, text_type)
        
    generate_banner()
    generate_logo()
    print("All assets generated successfully!")
