from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=20, help_text="Emoji icon")

    def __str__(self):
        return f"{self.icon} {self.name}"

    class Meta:
        verbose_name_plural = "Categories"

class Skill(models.Model):
    # Варианты для выбора способа связи
    CONTACT_CHOICES = [
        ('email', 'Email'),
        ('phone', 'Phone'),
        ('telegram', 'Telegram'),
        ('in_person', 'In Person'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='skills')
    # Поле owner связывает навык с конкретным пользователем
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skills')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, help_text="Set to 0 for Free/Swap")
    contact_preference = models.CharField(max_length=20, choices=CONTACT_CHOICES, default='email')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def average_rating(self):
        avg = self.reviews.aggregate(models.Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else 0

    @property
    def star_range(self):
        return range(1, 6)

class Review(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.skill.title} by {self.user.username}"

class Booking(models.Model):
    # Статусы заявки
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='bookings')
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_requests')
    message = models.TextField(help_text="Introduce yourself and say why you need this skill")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request for {self.skill.title} from {self.requester.username}"
