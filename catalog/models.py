from django.db import models


# ==========================
# Category Model
# ==========================

class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "categories"
        ordering = ["name"]
        verbose_name_plural = "Categories"


# ==========================
# Author Model
# ==========================

class Author(models.Model):

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    biography = models.TextField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        db_table = "authors"
        ordering = ["last_name", "first_name"]


# ==========================
# Book Model
# ==========================

class Book(models.Model):

    title = models.CharField(max_length=255)

    isbn = models.CharField(
        max_length=13,
        unique=True
    )

    description = models.TextField(blank=True)

    publisher = models.CharField(
        max_length=150,
        blank=True
    )

    publication_date = models.DateField(
        null=True,
        blank=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="books"
    )

    authors = models.ManyToManyField(
        Author,
        through="BookAuthor",
        related_name="books"
    )

    cover_image = models.URLField(
        max_length=500,
        blank=True
    )

    date_added = models.DateTimeField(auto_now_add=True)

    @property
    def total_copies(self):
        return self.copies.count()

    @property
    def available_copies(self):
        return self.copies.filter(
            status=BookCopy.Status.AVAILABLE
        ).count()

    @property
    def is_available(self):
        return self.available_copies > 0

    def __str__(self):
        return self.title

    class Meta:
        db_table = "books"
        ordering = ["title"]


# ==========================
# BookAuthor Junction Model
# ==========================

class BookAuthor(models.Model):

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="book_authors"
    )

    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        related_name="book_authors"
    )

    def __str__(self):
        return f"{self.book.title} - {self.author}"

    class Meta:
        db_table = "book_authors"

        constraints = [
            models.UniqueConstraint(
                fields=["book", "author"],
                name="unique_book_author"
            )
        ]


# ==========================
# Physical Book Copy Model
# ==========================

class BookCopy(models.Model):

    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        BORROWED = "BORROWED", "Borrowed"
        MAINTENANCE = "MAINTENANCE", "Maintenance"
        LOST = "LOST", "Lost"

    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT,
        related_name="copies"
    )

    barcode = models.CharField(
        max_length=50,
        unique=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE
    )

    shelf_location = models.CharField(
        max_length=50,
        blank=True
    )

    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.book.title} - {self.barcode}"

    class Meta:
        db_table = "book_copies"
        verbose_name_plural = "Book Copies"
        ordering = ["barcode"]