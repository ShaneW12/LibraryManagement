
from django.contrib import admin
from .models import Category, Author, Book, BookAuthor, BookCopy


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):

    list_display = ("first_name", "last_name")
    search_fields = ("first_name", "last_name")


class BookAuthorInline(admin.TabularInline):

    model = BookAuthor
    extra = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "isbn",
        "category",
        "publisher",
        "total_copies",
        "available_copies",
    )

    search_fields = ("title", "isbn", "publisher")

    list_filter = ("category",)

    readonly_fields = ("date_added",)

    inlines = [BookAuthorInline]


@admin.register(BookCopy)
class BookCopyAdmin(admin.ModelAdmin):

    list_display = (
        "barcode",
        "book",
        "status",
        "shelf_location",
        "date_added",
    )

    search_fields = (
        "barcode",
        "book__title",
        "shelf_location",
    )

    list_filter = (
        "status",
        "book__category",
    )

    readonly_fields = ("date_added", "status")

    autocomplete_fields = ("book",)
