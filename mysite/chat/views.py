from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth.models import User
from django.contrib.auth.signals import user_login_failed # fix to flaw 5
from django.dispatch import receiver # fix to flaw 5
from .models import Thread, Message
#from .models import Thread, Message, FailedLogin # fix to flaw 5
import sqlite3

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

# Flaw 3: Injection
# User's search word is added directly to the sqlite query
def search(request):
    query = request.GET.get("query", "")
    results = []

    if query:
        conn = sqlite3.connect("db.sqlite3")
        cursor = conn.cursor()

        # Flaw 3
        response = cursor.execute("SELECT id, header FROM chat_thread " \
            "WHERE header LIKE '%" + query + "%'").fetchall()

        # Fix to flaw 3, use parameter
        #sql = "SELECT id, header FROM chat_thread " \
        #    "WHERE header LIKE ?"
        #response = cursor.execute(sql, ("%" + query + "%",)).fetchall()

        for result in response:
            item = {'thread_id': result[0], 'thread_header':result[1]}
            results.append(item)

    threads = Thread.objects.all()
    return render(request, 'chat/index.html',
            {'threads': threads, 'query': query, 'results': results})

# Flaw 5: Security Logging and Monitoring Failures - fix
#@receiver(user_login_failed)
#def log_failed_login(sender, credentials, request, **kwargs):
#    if request:
#        username = credentials.get("username", "unknown")
#        ip_address = request.META.get("REMOTE_ADDR", "unknown")
#    FailedLogin.objects.create(username=username, ip_address=ip_address)
