from django.shortcuts import render, redirect
from django.urls import reverse
from markdown2 import Markdown
import random
from . import util
from django import forms
from django.http import HttpResponseRedirect
 

def normalize_title(title):
    return title.replace("-"," ").strip().lower()

class save_entryForm(forms.Form):
    title =forms.CharField(label="entry title", widget=forms.TextInput)
    content = forms.CharField(widget = forms.Textarea)
    edit= forms.BooleanField(initial= False , widget=forms.HiddenInput(),required= False)


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request,entry):
    entry_data=util.get_entry(entry)
   
    if entry is None:
        return render(request, "encyclopedia/save_entry.html",{
            "entryTitle":entry
        })
    markdowner=Markdown()
    return render(request,"encyclopedia/entry.html",{
        "title":entry,
        "content":markdowner.convert(entry_data)
    })
    
def save_entry(request):
    if request.method == "POST":
        form = save_entryForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content=form.cleaned_data["content"]
            util.save_entry(title,content)
            return HttpResponseRedirect(f"/wiki/{title}")
    else:
        form = save_entryForm()
        return render(request, "encyclopedia/save_entry.html",{
            "form":form
        })



def random_page(request):
    entries = util.list_entries()
    if entries:
        random_title= random.choice(entries)
        return HttpResponseRedirect(f"/wiki/{random_title}")
    else:
        return redirect("/")

def search(request):
    value = request.GET.get('q','')
    if (util.get_entry(value) is not None):
        return HttpResponseRedirect(f"/wiki/{value}")
    elif():
        substringEntries = []
        for entry in util.list_entries():
            if value.upper() in entry.upper():
                substringEntries.append(entry)
        return render(request,"encyclopedia/error.html",{
            "entries": subStringEntries,
            "search": True,
            "value": value

        }) 
    else:
        return render(request,"encyclopedia/error.html",{
            "message":f"no result found for '{value}'"
        })
    
def edit(request,entry):
    if request.method == "GET":
        content = util.get_entry(entry)
        if content is None:
            return render(request,"encyclopedia/save_entry.html",{
                "message":"page not found."
        })
        return  render(request,"encyclopedia/edit.html",{
            "title":entry,
            "content":content})   
    elif request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(entry,new_content)
        return HttpResponseRedirect(reverse("entry",args=[entry]))