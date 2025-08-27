from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Page
from .forms import PageForm


def page_list(request):
    pages = Page.objects.all().order_by("-created_at")
    return render(request, "pages/page_list.html", {"pages": pages})


def page_detail(request, pk):
    page = get_object_or_404(Page, pk=pk)
    return render(request, "pages/page_detail.html", {"page": page})


@login_required
def page_create(request):
    if request.method == "POST":
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("pages:page_list")
    else:
        form = PageForm()
    return render(request, "pages/page_form.html", {"form": form})


@login_required
def page_edit(request, pk):
    page = get_object_or_404(Page, pk=pk)
    if request.method == "POST":
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            return redirect("pages:page_detail", pk=pk)
    else:
        form = PageForm(instance=page)
    return render(request, "pages/page_form.html", {"form": form})


@login_required
def page_delete(request, pk):
    page = get_object_or_404(Page, pk=pk)
    if request.method == "POST":
        page.delete()
        return redirect("pages:page_list")
    return render(request, "pages/page_confirm_delete.html", {"page": page})

def page_create(request):
    if request.method == "POST":
        form = PageForm(request.POST)
        if form.is_valid():
            page = form.save(commit=False)
            page.author = request.user
            page.save()
            return redirect("pages:page_list")
    else:
        form = PageForm()
    return render(request, "pages/page_form.html", {"form": form})