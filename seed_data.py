import os
import django
import random
from decimal import Decimal

# Настройка окружения Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_skillswap.settings')
django.setup()

from django.contrib.auth.models import User
from skills.models import Category, Skill, Review, Booking

def seed():
    print("Starting data seeding...")

    # 1. Создание категорий
    categories_data = [
        ("Programming", "💻"),
        ("Languages", "🌍"),
        ("Music", "🎸"),
        ("Fitness", "🏃"),
        ("Arts & Crafts", "🎨"),
        ("Cooking", "🍳"),
        ("Academic Tutoring", "📚"),
        ("Photography", "📸"),
        ("Marketing", "📈"),
        ("Design", "🎨"),
    ]

    categories = []
    for name, icon in categories_data:
        cat, created = Category.objects.get_or_create(name=name, icon=icon)
        categories.append(cat)
    print(f"Created {len(categories)} categories.")

    # 2. Создание пользователей
    users = []
    user_names = ['alex_dev', 'maria_lang', 'john_music', 'sarah_fit', 'dmitry_photo', 'elena_art', 'kevin_cook']
    for username in user_names:
        user, created = User.objects.get_or_create(username=username)
        if created:
            user.set_password('password123')
            user.email = f"{username}@example.edu"
            user.save()
        users.append(user)
    print(f"Created {len(users)} users.")

    # 3. Данные для навыков
    skills_pool = [
        {
            'title': 'Python & Django Mentoring',
            'desc': 'I can help you build your first web app using Django. We can cover models, views, and REST API basics.',
            'cat': 'Programming',
            'price': 0.00,
            'contact': 'telegram'
        },
        {
            'title': 'Spanish Conversation Practice',
            'desc': 'Native speaker from Madrid. Let\'s practice speaking over coffee. Perfect for intermediate learners.',
            'cat': 'Languages',
            'price': 15.00,
            'contact': 'in_person'
        },
        {
            'title': 'Acoustic Guitar for Beginners',
            'desc': 'Learn basic chords and your favorite songs. I have an extra guitar if you don\'t have one yet.',
            'cat': 'Music',
            'price': 10.00,
            'contact': 'in_person'
        },
        {
            'title': 'Yoga & Meditation Session',
            'desc': 'Morning flow to start your day with energy. Suitable for all levels. Bring your own mat.',
            'cat': 'Fitness',
            'price': 0.00,
            'contact': 'email'
        },
        {
            'title': 'Portrait Photography Workshop',
            'desc': 'I will teach you how to use manual settings on your DSLR and how to work with natural light.',
            'cat': 'Photography',
            'price': 25.00,
            'contact': 'phone'
        },
        {
            'title': 'Watercolor Painting Basics',
            'desc': 'Express your creativity with watercolors. We will paint simple landscapes and flowers.',
            'cat': 'Arts & Crafts',
            'price': 5.00,
            'contact': 'telegram'
        },
        {
            'title': 'Authentic Italian Pasta from Scratch',
            'desc': 'Learn how to make handmade tagliatelle and a classic carbonara sauce. Ingredients included!',
            'cat': 'Cooking',
            'price': 20.00,
            'contact': 'in_person'
        },
        {
            'title': 'Calculus II Tutoring',
            'desc': 'Struggling with integrals? I can help you prepare for your midterms. I got an A+ last semester.',
            'cat': 'Academic Tutoring',
            'price': 0.00,
            'contact': 'email'
        },
        {
            'title': 'Social Media Marketing Tips',
            'desc': 'How to grow your personal brand on Instagram and TikTok. Content strategy and editing tools.',
            'cat': 'Marketing',
            'price': 12.50,
            'contact': 'telegram'
        },
        {
            'title': 'Logo Design in Adobe Illustrator',
            'desc': 'I can show you the basics of vector graphics and how to create professional-looking logos.',
            'cat': 'Design',
            'price': 18.00,
            'contact': 'email'
        },
        {
            'title': 'JavaScript Algorithms',
            'desc': 'Mastering LeetCode problems for interviews. Focus on Arrays, Linked Lists, and Trees.',
            'cat': 'Programming',
            'price': 0.00,
            'contact': 'telegram'
        },
        {
            'title': 'French for Travelers',
            'desc': 'Learn essential phrases for your next trip to Paris. Ordering food, asking directions, etc.',
            'cat': 'Languages',
            'price': 10.00,
            'contact': 'email'
        },
    ]

    created_skills = []
    for item in skills_pool:
        cat = Category.objects.filter(name=item['cat']).first()
        if not cat:
            continue
        owner = random.choice(users)
        skill, created = Skill.objects.get_or_create(
            title=item['title'],
            defaults={
                'description': item['desc'],
                'category': cat,
                'owner': owner,
                'price': Decimal(item['price']),
                'contact_preference': item['contact'],
                'is_available': True
            }
        )
        created_skills.append(skill)
    print(f"Created {len(created_skills)} skills.")

    # 4. Создание отзывов
    comments = [
        "Great session! Really helped me understand the topic.",
        "Very patient teacher, highly recommend.",
        "Exactly what I was looking for. Five stars!",
        "Super helpful and friendly. Will definitely book again.",
        "Clear explanations and very professional approach.",
        "Awesome experience, learned a lot in just one hour.",
        "The provider was very knowledgeable and kind.",
        "Highly recommended for anyone looking to level up their skills!"
    ]

    review_count = 0
    for skill in created_skills:
        # Добавим по 3-5 отзывов для каждого навыка
        num_reviews = random.randint(3, 5)
        potential_reviewers = [u for u in users if u != skill.owner]
        reviewers = random.sample(potential_reviewers, min(num_reviews, len(potential_reviewers)))
        
        for reviewer in reviewers:
            Review.objects.create(
                skill=skill,
                user=reviewer,
                rating=random.randint(3, 5),
                comment=random.choice(comments)
            )
            review_count += 1
    print(f"Created {review_count} reviews.")

    # 5. Создание нескольких заявок (Bookings)
    booking_count = 0
    for _ in range(8):
        skill = random.choice(created_skills)
        requester = random.choice([u for u in users if u != skill.owner])
        Booking.objects.create(
            skill=skill,
            requester=requester,
            message=f"Hi! I'm really interested in your {skill.title}. When are you free?",
            status=random.choice(['pending', 'accepted'])
        )
        booking_count += 1
    print(f"Created {booking_count} bookings.")

    print("Seeding complete!")

if __name__ == "__main__":
    seed()
