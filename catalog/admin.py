from django.contrib import admin

from .models import (
    Category,
    Author,
    Book,
    BookAuthor,
    BookCopy
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "first_name",
        "last_name"
    )

    search_fields = (
        "first_name",
        "last_name"
    )


class BookAuthorInline(admin.TabularInline):

    model = BookAuthor
    extra = 1


class BookCopyInline(admin.TabularInline):

    model = BookCopy
    extra = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "isbn",
        "category",
        "total_copies",
        "available_copies"
    )

    search_fields = (
        "title",
        "isbn"
    )

    list_filter = ("category",)

    inlines = [
        BookAuthorInline,
        BookCopyInline
    ]


@admin.register(BookCopy)
class BookCopyAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "book",
        "barcode",
        "status",
        "shelf_location"
    )

    list_filter = ("status",)

    search_fields = (
        "barcode",
        "book__title",
        "shelf_location"
    )