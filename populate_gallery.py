from gallery.models import Image

images_data = [
    ("Lumina", "Minimalist / Light", "https://images.unsplash.com/photo-1494438639946-1ebd1d20bf85?auto=format&fit=crop&q=80&w=1000"),
    ("Neon Soul", "Cyberpunk / Retro", "https://images.unsplash.com/photo-1550745165-9bc0b252726f?auto=format&fit=crop&q=80&w=1000"),
    ("Zenith", "Nature / Ethereal", "https://images.unsplash.com/photo-1518173946687-a4c8892bbd9f?auto=format&fit=crop&q=80&w=1000"),
    ("Fluidity", "Abstract / Motion", "https://images.unsplash.com/photo-1541701494587-cb58502866ab?auto=format&fit=crop&q=80&w=1000"),
    ("The Studio", "Interior / Minimal", "https://images.unsplash.com/photo-1484154218962-a197022b5858?auto=format&fit=crop&q=80&w=1000"),
    ("Horizon", "Calm / Nature", "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&q=80&w=1000"),
    ("Peaks", "Vibrant / Grandeur", "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&q=80&w=1000"),
    ("Nebula", "Cosmic / Mystery", "https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?auto=format&fit=crop&q=80&w=1000"),
]

for title, category, url in images_data:
    if not Image.objects.filter(title=title).exists():
        Image.objects.create(title=title, category=category, image_url=url)
        print(f"Created: {title}")
    else:
        print(f"Skipped: {title}")

print("Done!")
