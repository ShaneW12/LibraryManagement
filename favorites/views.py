from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.exceptions import PermissionDenied

from catalog.models import Book
from .models import Favorite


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

    Favorite.objects.get_or_create(
        user=request.user,
        book=book
    )

    return redirect("favorites:favorite_list")


@login_required
@require_POST
def remove_favorite(request, book_id):

    if not request.user.is_member:
        raise PermissionDenied

    Favorite.objects.filter(
        user=request.user,
        book_id=book_id
    ).delete()

    return redirect("favorites:favorite_list")