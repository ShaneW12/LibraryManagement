from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.exceptions import PermissionDenied

from catalog.models import Book
from .models import Favorite
from django.contrib import messages


@login_required
def favorite_list(request):

    if not request.user.is_member:
        raise PermissionDenied

    favorites = Favorite.objects.filter(
        user=request.user
    ).select_related("book")

    return render(
        request,
        "favorites/favorite_list.html",
        {"favorites": favorites}
    )



@login_required
@require_POST
def add_favorite(request, book_id):

    if not request.user.is_member:
        raise PermissionDenied

    book = get_object_or_404(Book, pk=book_id)

    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        book=book
    )

    if created:
        messages.success(
            request,
            f"{book.title} was added to your favorites."
        )
    else:
        messages.info(
            request,
            "This book is already in your favorites."
        )

    return redirect("favorites:favorite_list")




@login_required
@require_POST
def remove_favorite(request, book_id):

    if not request.user.is_member:
        raise PermissionDenied

    deleted, _ = Favorite.objects.filter(
        user=request.user,
        book_id=book_id
    ).delete()

    if deleted:
        messages.success(
            request,
            "Book removed from your favorites."
        )

    return redirect("favorites:favorite_list")
