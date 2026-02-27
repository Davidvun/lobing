"""
Loads sample rooms and services into the database.

Run with:
    python manage.py shell < seed_data.py
"""
from hotel.models import Room, Service

print("🌱 Seeding database...")

# Services
for s in [
    dict(title='Gorilla Trekking', description="Expert-guided gorilla trekking in Volcanoes National Park, Rwanda's most iconic wildlife experience.", icon='binoculars', order=1),
    dict(title='Travel Arrangements', description='We arrange all your travel needs — airport transfers, tours, and transportation across Rwanda.', icon='car', order=2),
    dict(title='Private Guide', description='Personal guide service with an expert local to ensure you get the best experience possible.', icon='person-hiking', order=3),
    dict(title='Free Wi-Fi', description='High-speed internet throughout the entire property to keep you connected during your stay.', icon='wifi', order=4),
    dict(title='Breakfast Included', description='Start every morning with a hearty traditional and continental breakfast.', icon='utensils', order=5),
    dict(title='Tour Packages', description='Curated multi-day Rwanda tours covering Akagera, Nyungwe, Lake Kivu, and Volcanoes N.P.', icon='map-marked-alt', order=6),
]:
    obj, created = Service.objects.get_or_create(title=s['title'], defaults=s)
    print(f"  {'✓ Created' if created else '• Exists'}: Service – {s['title']}")

# Rooms
for r in [
    dict(name='Bedroom One', category='single', description='A cozy single room with beautiful views of the surrounding gardens. Perfect for solo travelers seeking a peaceful retreat near the volcanoes.', price_per_night=40, capacity=2, amenities='Free WiFi, Hot Shower, Breakfast Included, Garden View', is_available=True),
    dict(name='King Suite', category='suite', description='Our premium king-size en-suite room with stunning volcano views. Features a private bathroom and all modern amenities for a luxurious stay.', price_per_night=50, capacity=2, amenities='Free WiFi, Hot Shower, Breakfast Included, Volcano View, King Bed, En-Suite Bathroom', is_available=True),
    dict(name='Double Room', category='double', description='Flexible double or twin bed configuration. Ideal for couples or friends traveling together. Comfortable and well-appointed with warm African decor.', price_per_night=45, capacity=2, amenities='Free WiFi, Hot Shower, Breakfast Included, Double or Twin Bed', is_available=True),
    dict(name='Family Room', category='family', description='Spacious family room accommodating up to 4 guests. Includes extra beds and all the comforts of home for a memorable family stay in Rwanda.', price_per_night=75, capacity=4, amenities='Free WiFi, Hot Shower, Breakfast Included, Extra Beds, Garden Access', is_available=True),
]:
    obj, created = Room.objects.get_or_create(name=r['name'], defaults=r)
    print(f"  {'✓ Created' if created else '• Exists'}: Room – {r['name']} (${r['price_per_night']}/night)")

print("\n✅ Done! Visit http://127.0.0.1:8000/ to see your site.")
print("   Admin login: http://127.0.0.1:8000/login/")
