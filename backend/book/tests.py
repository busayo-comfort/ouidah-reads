import json

from django.test import TestCase
from django.urls import reverse

from .models import Book, Borrow, Member


class BorrowBookViewTests(TestCase):
    def setUp(self):
        self.member = Member.objects.create(name="Test Member", email="test@example.com")
        self.book = Book.objects.create(title="Test Book", author="Test Author")
        self.url = reverse("borrow_book")

    def post_borrow(self, member_id=None, book_id=None):
        return self.client.post(
            self.url,
            data=json.dumps({
                "member_id": member_id if member_id is not None else self.member.pk,
                "book_id": book_id if book_id is not None else self.book.pk,
            }),
            content_type="application/json",
        )

    def test_non_post_method_returns_405(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 405)
        self.assertEqual(response["Allow"], "POST")

    def test_missing_member_or_book_returns_404(self):
        for member_id, book_id in (
            (self.member.pk + 1, self.book.pk),
            (self.member.pk, self.book.pk + 1),
        ):
            with self.subTest(member_id=member_id, book_id=book_id):
                response = self.post_borrow(member_id, book_id)
                self.assertEqual(response.status_code, 404)

    def test_unavailable_book_returns_400(self):
        self.book.available = False
        self.book.save(update_fields=["available"])

        response = self.post_borrow()

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "This book is already on loan")
        self.assertEqual(Borrow.objects.count(), 0)

    def test_available_book_is_borrowed(self):
        response = self.post_borrow()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["message"], "Borrowed")
        self.book.refresh_from_db()
        self.assertFalse(self.book.available)
        self.assertTrue(Borrow.objects.filter(book=self.book, member=self.member).exists())
