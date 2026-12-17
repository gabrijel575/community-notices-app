from django.shortcuts import render, redirect, get_object_or_404
from .models import Notice
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, NoticeForm
from django.db.models import Q



def notices(request):
    user_search = request.GET.get("user_search", "").strip()
    notice_items = Notice.objects.filter(is_approved=True).order_by("-date")

    if user_search:
        notice_items = notice_items.filter(
            Q(title__icontains=user_search) |
            Q(description__icontains=user_search) |
            Q(category__icontains=user_search) |
            Q(location__icontains=user_search)
        )

    pending_count = Notice.objects.filter(is_approved=False).count() if request.user.is_staff else 0
    return render(request, "community_notices_app/base.html", {
        "notices": notice_items,
        "pending_count": pending_count
    })


@login_required
def notices_dashboard(request):
    user_search = request.GET.get("user_search", "").strip()
    user_notices = Notice.objects.filter(author=request.user).order_by("-date")

    if user_search:
        user_notices = user_notices.filter(
            Q(title__icontains=user_search) |
            Q(description__icontains=user_search) |
            Q(category__icontains=user_search) |
            Q(location__icontains=user_search)
        )

    return render(request, "community_notices_app/my_notices.html", {
        "notices": user_notices
    })


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
                user = form.save()
                auth_login(request, user)
                return redirect('notices')
    else:
         form = CustomUserCreationForm()

    return render(request, "community_notices_app/register.html", {'form': form})


@login_required
def create_notices(request):
    if request.method == "POST":
        notice_form = NoticeForm(request.POST,request.FILES)
        if notice_form.is_valid():
            notice = notice_form.save(commit=False)
            notice.author = request.user
            notice.save()
            return redirect('notices')
    
    else:
         notice_form = NoticeForm()

    return render(request, "community_notices_app/create_notice.html", {"notice_form":notice_form})


@login_required
def delete_notice(request, notice_id):
     live_notice = get_object_or_404(Notice, id=notice_id)

     if request.method == "POST" and request.user == live_notice.author:
        live_notice.delete()
          
     return redirect("my_notices")


@login_required
def edit_notice(request, notice_id):
     live_notice = get_object_or_404(Notice, id=notice_id)
     if live_notice.author != request.user: return redirect("my_notices")
     if request.method == "POST":
        form = NoticeForm(request.POST,request.FILES, instance = live_notice)
        if form.is_valid():
            notice = form.save(commit=False)
            notice.author = request.user
            notice.is_approved=False
            notice.save()
            return redirect('notices')
     else:
         form = NoticeForm(instance=live_notice)
     return render(request, "community_notices_app/edit_notice.html", {"notice_form": form})

# Code polish, GIT and GitHub setup