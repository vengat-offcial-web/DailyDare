from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Challenge, UserChallenge, UserProfile
@login_required(login_url='login')
def home(request):
    random_dare = Challenge.objects.order_by('?').first()
    context = {'dare': random_dare}
    return render(request, 'home.html', context)


def accept_dare(request, dare_id):
    selected_dare = get_object_or_404(Challenge, id=dare_id)

    new_attempt = UserChallenge.objects.create(
        user=request.user,
        challenge=selected_dare,
        status="IN_PROGRESS"
    )

    return redirect('active_dare', attempt_id=new_attempt.id)


def active_dare(request, attempt_id):
    current_attempt = get_object_or_404(UserChallenge, id=attempt_id)
    remaining_seconds = current_attempt.challenge.time_limit * 60

    context = {
        'attempt': current_attempt,
        'remaining_seconds': remaining_seconds
    }
    return render(request, 'active_dare.html', context)


def complete_dare(request, attempt_id):
    current_attempt = get_object_or_404(UserChallenge, id=attempt_id)
    current_attempt.status = "COMPLETED"
    current_attempt.save()

    return redirect('home')


def giveup_dare(request, attempt_id):
    current_attempt = get_object_or_404(UserChallenge, id=attempt_id)
    current_attempt.status = "FAILED"
    current_attempt.save()

    return redirect('home')