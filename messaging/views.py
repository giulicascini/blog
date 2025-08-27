# messaging/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message
from .forms import MessageForm

def message_list(request):
    messages = Message.objects.order_by('-created_at')
    return render(request, "messaging/message_list.html", {"messages": messages})

@login_required
def message_create(request):
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.author = request.user
            msg.save()
            return redirect("messaging:message_list")
    else:
        form = MessageForm()
    return render(request, "messaging/message_form.html", {"form": form})


