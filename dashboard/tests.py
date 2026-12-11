
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

from accounts.models import User
from catalog.models import Category, Book, BookCopy
from favorites.models import Favorite
from circulation.models import Loan


class LibrarySystemTests(TestCase):

    def setUp(self):

        self.member = User.objects.create_user(
            username="testmember",
            email="member@example.com",
            password="TestPassword123!",
            role=User.Role.MEMBER
        )

        self.employee = User.objects.create_user(
            username="testemployee",
            email="employee@example.com",
            password="TestPassword123!",
            role=User.Role.EMPLOYEE
        )

        self.category = Category.objects.create(
            name="Fiction"
        )

        self.book = Book.objects.create(
            title="Test Book",
            isbn="9780743273565",
            category=self.category
        )

        self.copy = BookCopy.objects.create(
            book=self.book,
            barcode="TEST-001",
            status=BookCopy.Status.AVAILABLE
        )

    def test_homepage(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_catalog(self):
        response = self.client.get(reverse("book_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.book.title)

    def test_book_availability(self):
        self.assertTrue(self.book.is_available)
        self.assertEqual(self.book.available_copies, 1)

    def test_add_favorite(self):

        self.client.force_login(self.member)

        self.client.post(
            reverse(
                "favorites:add_favorite",
                args=[self.book.id]
            )
        )

        self.assertTrue(
            Favorite.objects.filter(
                user=self.member,
                book=self.book
            ).exists()
        )

    def test_duplicate_favorites(self):

        self.client.force_login(self.member)

        url = reverse(
            "favorites:add_favorite",
            args=[self.book.id]
        )

        self.client.post(url)
        self.client.post(url)

        self.assertEqual(
            Favorite.objects.filter(
                user=self.member,
                book=self.book
            ).count(),
            1
        )

    def test_remove_favorite(self):

        Favorite.objects.create(
            user=self.member,
            book=self.book
        )

        self.client.force_login(self.member)

        self.client.post(
            reverse(
                "favorites:remove_favorite",
                args=[self.book.id]
            )
        )

        self.assertFalse(
            Favorite.objects.filter(
                user=self.member,
                book=self.book
            ).exists()
        )

    def test_employee_checkout(self):

        self.client.force_login(self.employee)

        response = self.client.post(
            reverse("circulation:loan_list"),
            {
                "member": self.member.id,
                "book_copy": self.copy.id
            }
        )

        self.assertEqual(response.status_code, 302)

        self.copy.refresh_from_db()

        self.assertEqual(
            self.copy.status,
            BookCopy.Status.BORROWED
        )

        self.assertTrue(
            Loan.objects.filter(
                member=self.member,
                book_copy=self.copy
            ).exists()
        )

    def test_employee_return(self):

        self.copy.status = BookCopy.Status.BORROWED
        self.copy.save()

        loan = Loan.objects.create(
            member=self.member,
            book_copy=self.copy,
            checked_out_by=self.employee
        )

        self.client.force_login(self.employee)

        self.client.post(
            reverse(
                "circulation:return_book",
                args=[loan.id]
            )
        )

        loan.refresh_from_db()
        self.copy.refresh_from_db()

        self.assertIsNotNone(loan.returned_at)

        self.assertEqual(
            self.copy.status,
            BookCopy.Status.AVAILABLE
        )

    def test_overdue_loan(self):

        loan = Loan.objects.create(
            member=self.member,
            book_copy=self.copy,
            checked_out_by=self.employee,
            due_date=timezone.localdate() - timedelta(days=1)
        )

        self.assertTrue(loan.is_overdue)
        self.assertEqual(loan.status, "Overdue")

    def test_employee_dashboard_access(self):

        self.client.force_login(self.employee)

        response = self.client.get(
            reverse("dashboard:dashboard_home")
        )

        self.assertEqual(response.status_code, 200)

    def test_member_dashboard_access_denied(self):

        self.client.force_login(self.member)

        response = self.client.get(
            reverse("dashboard:dashboard_home")
        )

        self.assertEqual(response.status_code, 403)

    def test_member_cannot_checkout(self):

        self.client.force_login(self.member)

        response = self.client.post(
            reverse("circulation:loan_list"),
            {
                "member": self.member.id,
                "book_copy": self.copy.id
            }
        )

        self.assertEqual(response.status_code, 403)

        self.assertEqual(Loan.objects.count(), 0)
