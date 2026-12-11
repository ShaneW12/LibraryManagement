
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.utils import timezone

from accounts.models import User
from catalog.models import Book, BookCopy, Category
from circulation.models import Loan
from favorites.models import Favorite


@login_required
def dashboard_home(request):

    if not request.user.is_employee:
        raise PermissionDenied

    today = timezone.localdate()

    # Inventory statistics
    total_books = Book.objects.count()

    total_copies = BookCopy.objects.count()

    available_copies = BookCopy.objects.filter(
        status=BookCopy.Status.AVAILABLE
    ).count()

    borrowed_copies = BookCopy.objects.filter(
        status=BookCopy.Status.BORROWED
    ).count()

    maintenance_copies = BookCopy.objects.filter(
        status=BookCopy.Status.MAINTENANCE
    ).count()

    lost_copies = BookCopy.objects.filter(
        status=BookCopy.Status.LOST
    ).count()

    # User statistics
    total_members = User.objects.filter(
        role=User.Role.MEMBER
    ).count()

    total_employees = User.objects.filter(
        role=User.Role.EMPLOYEE
    ).count()

    # Circulation statistics
    total_loans = Loan.objects.count()

    active_loans = Loan.objects.filter(
        returned_at__isnull=True
    ).count()

    completed_loans = Loan.objects.filter(
        returned_at__isnull=False
    ).count()

    overdue_loans = Loan.objects.filter(
        returned_at__isnull=True,
        due_date__lt=today
    )

    overdue_count = overdue_loans.count()

    # Most frequently borrowed books
    popular_books = Book.objects.annotate(
        loan_count=Count("copies__loans")
    ).filter(
        loan_count__gt=0
    ).order_by("-loan_count", "title")[:5]

    # Most frequently favorited books
    favorite_books = Book.objects.annotate(
        favorite_count=Count("favorites")
    ).filter(
        favorite_count__gt=0
    ).order_by("-favorite_count", "title")[:5]

    # Category distribution
    categories = Category.objects.annotate(
        book_count=Count("books")
    ).order_by("-book_count")

    # Inventory percentages
    availability_rate = round(
        available_copies / total_copies * 100, 1
    ) if total_copies else 0

    utilization_rate = round(
        borrowed_copies / total_copies * 100, 1
    ) if total_copies else 0

    # Recent transactions
    recent_loans = Loan.objects.select_related(
        "member",
        "book_copy__book"
    ).order_by("-checkout_date")[:10]

    context = {
        "total_books": total_books,
        "total_copies": total_copies,
        "available_copies": available_copies,
        "borrowed_copies": borrowed_copies,
        "maintenance_copies": maintenance_copies,
        "lost_copies": lost_copies,
        "total_members": total_members,
        "total_employees": total_employees,
        "total_loans": total_loans,
        "active_loans": active_loans,
        "completed_loans": completed_loans,
        "overdue_count": overdue_count,
        "overdue_loans": overdue_loans.select_related(
            "member",
            "book_copy__book"
        ).order_by("due_date"),
        "popular_books": popular_books,
        "favorite_books": favorite_books,
        "categories": categories,
        "availability_rate": availability_rate,
        "utilization_rate": utilization_rate,
        "recent_loans": recent_loans,
        "total_favorites": Favorite.objects.count(),
    }

    return render(
        request,
        "dashboard/dashboard_home.html",
        context
    )
