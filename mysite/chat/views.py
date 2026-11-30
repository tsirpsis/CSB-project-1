from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Thread, Message
from django.contrib.auth.models import User

def index(request):
    if request.method == "POST":
        header = request.POST["header"]
        content = request.POST["content"]

        Thread.objects.create(user=request.user, header=header,
                              content=content, pub_date=timezone.now())
        return redirect("/chat/")

    all_threads = Thread.objects.all()
    return render(request, "chat/index.html", {"threads": all_threads})

def thread(request, thread_id):
    thread = get_object_or_404(Thread, pk=thread_id)

    if request.method == "POST":
        content = request.POST["content"]

        Message.objects.create(user=request.user, thread=thread,
                               message=content)
        return redirect(f"/chat/{thread_id}/")

    return render(request, "chat/thread.html", {"thread": thread})

# Flaw 1: Broken access control
# No check if the user deleting the thread also made it
@login_required
def delete_thread(request):
    t = Thread.objects.get(pk=request.POST.get('id'))
    t.delete()

    return redirect('/chat/')

# Flaw 1: Broken access control
# User page is accessible for another user
@login_required
def userpage(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    threads = Thread.objects.filter(user=user)

    return render(request, "chat/userpage.html",
                {"threads": threads, "user": user})

# Flaw 1: Broken access control - fix
# Access the current user through user object
#@login_required
#def delete_thread(request):
#    t = Thread.objects.get(pk=request.POST.get('id'))
#    if t.user == request.user:
#        t.delete()

#    return redirect('/chat/')

# Flaw 1: Broken access control - fix
# Don't show user id in url
# Check that current user is authorized
#@login_required
#def userpage(request):
#    threads = Thread.objects.filter(user=request.user)

#    return render(request, "chat/userpage.html", {"threads": threads})
