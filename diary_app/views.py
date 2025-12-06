from django.shortcuts import render, redirect
from diary_app.forms import EntryForm
from diary_app.models import Entry
from django.http import HttpResponseRedirect

from django.contrib.auth.decorators import login_required
# Create your views here.

def index(request):
    return render(
        request,
        "index.html"
    )
def entry_list(request):
    entries=Entry.objects.all()
    return render(
        request,
        "entry_list.html",
        {"entries":entries},
    )

def entry_detail(request, pk):
    entry=Entry.objects.get(pk=pk)
    return render(
        request,
        "entry_detail.html",
        {"entry":entry},
    )

@login_required
def entry_create(request):
    if request.method == "GET":
        form = EntryForm()
        return render(
            request,
            "entry_create.html",
            {"form":form},
        )
    else:
        form = EntryForm(request.POST)
        if form.is_valid():
            entry= form.save(commit=False)
            entry.user= request.user
            entry.save()
            return render(request, "entry_list.html", {"entry":entry},)
        


@login_required
def entry_delete(request, pk):
    entry=Entry.objects.get(pk=pk)
    entry.delete()
    return redirect("entry_list")

        
@login_required
def entry_update(request, pk):
    if request.method=="GET":
        entry=Entry.objects.get(pk=pk)
        form= EntryForm(instance=entry)
        return render(
            request,
            "entry_create.html",
            {"form":form},
        )
    else:
        entry=Entry.objects.get(pk=pk)
        form= EntryForm(request.POST, instance=entry)
        if form.is_valid():
            entry=form.save()
            return redirect("entry_list")
        else:
            return redirect("entry_list")
        