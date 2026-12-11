
from datetime import timedelta

from django.db import models
from django.conf import settings
from django.utils import timezone
from catalog.models import BookCopy


def default_due_date():
    return timezone.localdate() + timedelta(days=14)


class Loan(models.Model):

    member = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="loans"
    )

    book_copy = models.ForeignKey(
        BookCopy,
        on_delete=models.PROTECT,
        related_name="loans"
    )

    checked_out_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="processed_loans"
    )

    checkout_date = models.DateTimeField(auto_now_add=True)

    due_date = models.DateField(default=default_due_date)

    returned_at = models.DateTimeField(
        null=True,
        blank=True
    )

    @property
    def is_overdue(self):
        return (
            self.returned_at is None
            and timezone.localdate() > self.due_date
        )

    @property
    def status(self):
        if self.returned_at:
            return "Returned"

        if self.is_overdue:
            return "Overdue"

        return "Borrowed"

    def __str__(self):
        return f"{self.member.username} - {self.book_copy.book.title}"

    class Meta:
        db_table = "loans"
        ordering = ["-checkout_date"]
