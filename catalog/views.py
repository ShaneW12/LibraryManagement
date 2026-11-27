from django.shortcuts import render
from django.db.models import Count, Q

from .models import Book, BookCopy, Category
from django.shortcuts import render, get_object_or_404


def home(request):

    featured_books = (
        Book.objects
        .select_related("category")
        .prefetch_related("authors")
        .order_by("-date_added")[:6]
    )

    context = {
        "featured_books": featured_books,
        "total_books": Book.objects.count(),
        "available_copies": BookCopy.objects.filter(
            status=BookCopy.Status.AVAILABLE
        ).count(),
        "total_categories": Category.objects.count(),
    }

    return render(request, "index.html", context)


def book_list(request):

    books = (
        Book.objects
        .select_related("category")
        .prefetch_related("authors")
        .all()
    )

    categories = Category.objects.all()

    search_query = request.GET.get("q", "").strip()
    selected_category = request.GET.get("category", "")

    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(isbn__icontains=search_query) |
            Q(authors__first_name__icontains=search_query) |
            Q(authors__last_name__icontains=search_query)
        ).distinct()

    if selected_category.isdigit():
        books = books.filter(
            category_id=int(selected_category)
        )

    context = {
        "books": books,
        "categories": categories,
        "search_query": search_query,
        "selected_category": selected_category,
    }

    return render(
        request,
        "catalog/book_list.html",
        context
    )
def book_detail(request, book_id):

    book = get_object_or_404(
        Book.objects
        .select_related("category")
        .prefetch_related("authors"),
        pk=book_id
    )

    context = {
        "book": book,
    }

    return render(
        request,
        "catalog/book_detail.html",
        context
    )
