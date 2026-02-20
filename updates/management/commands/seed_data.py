import os
import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from updates.models import FieldUpdate
from django.core.files import File
from PIL import Image, ImageDraw
from io import BytesIO
from django.conf import settings

class Command(BaseCommand):
    help = 'Seed the database with sample users and field updates'

    def handle(self, *args, **options):
        users = []
        for i in range(1, 4):
            username = f'farmer{i}'
            email = f'farmer{i}@example.com'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password='password123'
                )
                users.append(user)
                self.stdout.write(f'Created user: {username}')
            else:
                users.append(User.objects.get(username=username))

        seed_dir = os.path.join(settings.MEDIA_ROOT, 'seed')
        os.makedirs(seed_dir, exist_ok=True)

        image_files = []
        categories = ['pest', 'weather', 'crop', 'fertilizer', 'general']
        for cat in categories:
            img_path = os.path.join(seed_dir, f'{cat}.jpg')
            if not os.path.exists(img_path):
                img = Image.new('RGB', (400, 300), color=(
                    random.randint(50, 200),
                    random.randint(50, 200),
                    random.randint(50, 200)
                ))
                draw = ImageDraw.Draw(img)
                draw.text((150, 140), cat.capitalize(), fill=(255, 255, 255))
                img.save(img_path)
                self.stdout.write(f'Created sample image: {cat}.jpg')
            image_files.append(img_path)

        titles = [
            "Aphids spotted in North Field",
            "Heavy rain expected tomorrow",
            "Corn reaching tasseling stage",
            "Try nitrogen-rich fertilizer",
            "General farm update"
        ]
        messages = [
            "Large infestation of aphids on soybean. Immediate action recommended.",
            "Weather radar shows heavy rainfall moving in. Consider delaying harvest.",
            "Crops are healthy and entering tasseling. Expect good yield.",
            "Applying urea at 50 lbs/acre showed great results last season.",
            "Just a general note: farm equipment maintenance scheduled for next week."
        ]

        for i, user in enumerate(users * 3):
            title = random.choice(titles)
            message = random.choice(messages)
            category = random.choice([c[0] for c in FieldUpdate.CATEGORY_CHOICES])
            img_path = random.choice(image_files)
            with open(img_path, 'rb') as f:
                update = FieldUpdate(
                    author=user,
                    title=f"{title} - {i}",
                    message=message,
                    category=category
                )
                update.save()
                update.image.save(os.path.basename(img_path), File(f), save=True)
                self.stdout.write(f'Created update: {update.title}')

        self.stdout.write(self.style.SUCCESS('Successfully seeded data'))
