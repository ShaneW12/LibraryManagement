from django.db import models
from django.conf import settings
from catalog.models import Book


class Favorite(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="favorites"
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="favorites"
    )

    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

    class Meta:
        db_table = "favorites"

        ordering = ["-date_added"]

        constraints = [
            models.UniqueConstraint(
                fields=["user", "book"],
                name="unique_user_favorite"
            )
        ]