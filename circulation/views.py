
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST
from django.db import transaction
from django.utils import timezone

from catalog.models import BookCopy
from .models import Loan
from .forms import CheckoutForm
from django.contrib import messages


@login_required
def loan_list(request):

    form = None

    loans = Loan.objects.select_related(
        "member",
        "book_copy",
        "book_copy__book"
    )

    if request.user.is_employee:

        form = CheckoutForm(request.POST or None)

        if request.method == "POST" and form.is_valid():

            with transaction.atomic():

                book_copy = BookCopy.objects.select_for_update().get(
                    pk=form.cleaned_data["book_copy"].pk
                )

                if book_copy.status == BookCopy.Status.AVAILABLE:

                    Loan.objects.create(
                        member=form.cleaned_data["member"],
                        book_copy=book_copy,
                        checked_out_by=request.user
                    )

                    book_copy.status = BookCopy.Status.BORROWED
                    book_copy.save(update_fields=["status"])

                    messages.success(
                        request,
                        f"{book_copy.book.title} was checked out successfully."
)

                    return redirect("circulation:loan_list")

                form.add_error(
                    "book_copy",
                    "This copy is no longer available."
                )

    elif request.user.is_member:

        if request.method == "POST":
            raise PermissionDenied

        loans = loans.filter(member=request.user)

    else:
        raise PermissionDenied

    return render(
        request,
        "circulation/loan_list.html",
        {
            "loans": loans,
            "form": form
        }
    )


@login_required
@require_POST
def return_book(request, loan_id):

    if not request.user.is_employee:
        raise PermissionDenied

    with transaction.atomic():

        existing_loan = get_object_or_404(Loan, pk=loan_id)

        book_copy = BookCopy.objects.select_for_update().get(
            pk=existing_loan.book_copy_id
        )

        loan = Loan.objects.select_for_update().get(pk=loan_id)

        if loan.returned_at is None:

            loan.returned_at = timezone.now()
            loan.save(update_fields=["returned_at"])

            book_copy.status = BookCopy.Status.AVAILABLE
            book_copy.save(update_fields=["status"])
            messages.success(
                request,
                f"{book_copy.book.title} was returned successfully."
)

    return redirect("circulation:loan_list")
