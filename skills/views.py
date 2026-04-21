from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Skill, Category, Review, Booking
from .forms import SkillForm, ReviewForm, BookingForm, UserRegistrationForm

def index(request):
    # Поиск по заголовку или описанию
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    
    skills = Skill.objects.filter(is_available=True).order_by('-created_at')
    
    if query:
        skills = skills.filter(Q(title__icontains=query) | Q(description__icontains=query))
    
    if category_id:
        skills = skills.filter(category_id=category_id)
        
    categories = Category.objects.all()
    return render(request, 'skills/index.html', {
        'skills': skills,
        'categories': categories,
        'current_category': int(category_id) if category_id else None,
        'query': query
    })

def skill_detail(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    reviews = skill.reviews.all().order_by('-created_at')
    
    # Форма для отзыва (только для залогиненных)
    review_form = ReviewForm()
    booking_form = BookingForm()
    
    if request.method == 'POST':
        if 'submit_review' in request.POST and request.user.is_authenticated:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.skill = skill
                review.user = request.user
                review.save()
                messages.success(request, "Your review has been added!")
                return redirect('skill_detail', pk=pk)
        
        if 'submit_booking' in request.POST and request.user.is_authenticated:
            form = BookingForm(request.POST)
            if form.is_valid():
                booking = form.save(commit=False)
                booking.skill = skill
                booking.requester = request.user
                booking.save()
                messages.success(request, "Booking request sent!")
                return redirect('skill_detail', pk=pk)

    return render(request, 'skills/skill_detail.html', {
        'skill': skill,
        'reviews': reviews,
        'review_form': review_form,
        'booking_form': booking_form
    })

@login_required
def skill_create(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.owner = request.user
            skill.save()
            messages.success(request, "Skill post created successfully!")
            return redirect('dashboard')
    else:
        form = SkillForm()
    return render(request, 'skills/skill_form.html', {'form': form, 'action': 'Create'})

@login_required
def skill_update(request, pk):
    skill = get_object_or_404(Skill, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, "Skill updated!")
            return redirect('dashboard')
    else:
        form = SkillForm(instance=skill)
    return render(request, 'skills/skill_form.html', {'form': form, 'action': 'Update'})

@login_required
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk, owner=request.user)
    if request.method == 'POST':
        skill.delete()
        messages.success(request, "Skill deleted.")
        return redirect('dashboard')
    return render(request, 'skills/skill_confirm_delete.html', {'skill': skill})

@login_required
def dashboard(request):
    my_skills = Skill.objects.filter(owner=request.user)
    my_requests = Booking.objects.filter(requester=request.user)
    incoming_requests = Booking.objects.filter(skill__owner=request.user)
    
    return render(request, 'skills/dashboard.html', {
        'my_skills': my_skills,
        'my_requests': my_requests,
        'incoming_requests': incoming_requests
    })

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created! You can now login.")
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def update_booking_status(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk, skill__owner=request.user)
    if status in ['accepted', 'rejected']:
        booking.status = status
        booking.save()
        messages.success(request, f"Booking {status}!")
    return redirect('dashboard')
