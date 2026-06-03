from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Job, SavedJob

def job_list(request):
    jobs = Job.objects.filter(is_active=True).order_by('-posted_at')
    job_type = request.GET.get('job_type')
    search = request.GET.get('search')
    
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    if search:
        jobs = jobs.filter(title__icontains=search) | jobs.filter(company__icontains=search)
    
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    is_saved = False
    if request.user.is_authenticated:
        is_saved = SavedJob.objects.filter(user=request.user, job=job).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'is_saved': is_saved})

@login_required
def save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    saved, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved.delete()
        messages.success(request, 'Job removed from saved jobs')
    else:
        messages.success(request, 'Job saved successfully!')
    return redirect('job_detail', pk=pk)

@login_required
def saved_jobs(request):
    saved = SavedJob.objects.filter(user=request.user).order_by('-saved_at')
    return render(request, 'jobs/saved_jobs.html', {'saved_jobs': saved})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('job_list')
    else:
        form = UserCreationForm()
    return render(request, 'jobs/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('job_list')
    else:
        form = AuthenticationForm()
    return render(request, 'jobs/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('job_list')