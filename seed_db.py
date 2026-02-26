import os
import django
import sys

# Add the project directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maison_rose.settings')
django.setup()

from api.models import Category, Product
from django.utils.text import slugify

def seed_data():
    categories = ['ceramics', 'textiles', 'jewelry', 'woodwork']
    
    cat_objs = {}
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(
            name=cat_name.capitalize(),
            slug=cat_name
        )
        cat_objs[cat_name] = cat
        print(f"Category {cat_name} {'created' if created else 'already exists'}")

    products = [
        {
            "name": "Lavender Dream Bar",
            "price": 12.00,
            "description": "Calming lavender essential oils mixed with organic shea butter.",
            "category": "ceramics"
        },
        {
            "name": "Rose Gold Candle",
            "price": 24.00,
            "description": "A romantic blend of rose water, ivy, and spring musk.",
            "category": "textiles"
        },
        {
            "name": "Spa Day Kit",
            "price": 45.00,
            "description": "Complete relaxation set including bath salts, oil, and soap.",
            "category": "jewelry"
        }
    ]

    for p_data in products:
        category = cat_objs[p_data['category']]
        product, created = Product.objects.get_or_create(
            name=p_data['name'],
            defaults={
                'price': p_data['price'],
                'description': p_data['description'],
                'category': category
            }
        )
        print(f"Product {p_data['name']} {'created' if created else 'already exists'}")

if __name__ == '__main__':
    seed_data()
