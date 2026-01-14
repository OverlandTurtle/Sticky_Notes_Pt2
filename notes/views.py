from django.shortcuts import render, get_object_or_404, redirect
from .models import Note
from .forms import NoteForm


# Create your views here.
def note_list(request):
    """
    View to display list of all notes.

    :param request: HTTP request object.
    :return: Rendered template with a list of notes
    """
    notes = Note.objects.order_by("id")
    context = {
        "notes": notes,
        "page_title": "List of Notes",
    }
    return render(request, "notes/note_list.html", context)


def note_detail(request, pk):
    """
    View to display details of specific note

    :param request: HTTP request object.
    :param pk: Primary key of note
    :return: Rendered template with
    details of specified note
    """
    note = get_object_or_404(Note, pk=pk)
    context = {
        "note": note,
    }
    return render(request, "notes/note_detail.html", context)


def note_create(request):
    """
    View to create a new note.
    :param request: HTTP request object.
    :return: Rendered template for
    creating new note.
    If form is invalid, show message and errors.
    """

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.save()
            return redirect("note_list")

    else:
        form = NoteForm()

    context = {"form": form}

    return render(request, "notes/note_form.html", context)


def note_update(request, pk):
    """
    View to update an existing note.
    :param request: HTTP request object.
    :param pk: Primary key of the note to be updated.
    :return: Rendered template or redirect after successful update.
    If form is invalid, show message and errors.
    """
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            note = form.save(commit=False)
            note.save()
            return redirect("note_list")

    else:
        form = NoteForm(instance=note)

    context = {"form": form}

    return render(request, "notes/note_form.html", context)


def note_delete(request, pk):
    """
    View to delete an existing note.
    :param request: HTTP request object.
    :param pk: Primary key of note to be deleted.
    :return: Redirect to the note list after delete.
    """

    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    return render(
        request,
        "notes/note_confirm_delete.html",
        {"note": note},
    )
