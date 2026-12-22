from django.shortcuts import render
import json

from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Borrow, Member
# Create your views here.

def book_list(request):
    books = list(Book.objects.values())
    return JsonResponse({"books": books})

def available_book_list(request):
    books = list(Book.objects.filter(available=True).values())
    return JsonResponse({"books": books})


@csrf_exempt
def borrow_book(request):
    if request.method != "POST":
        response = JsonResponse({"error": "Method not allowed"}, status=405)
        response["Allow"] = "POST"
        return response

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    if not isinstance(data, dict) or "member_id" not in data or "book_id" not in data:
        return JsonResponse({"error": "member_id and book_id are required"}, status=400)

    try:
        member = Member.objects.get(pk=data["member_id"])
    except (Member.DoesNotExist, TypeError, ValueError):
        return JsonResponse({"error": "Member not found"}, status=404)

    try:
        book = Book.objects.get(pk=data["book_id"])
    except (Book.DoesNotExist, TypeError, ValueError):
        return JsonResponse({"error": "Book not found"}, status=404)

    if not book.available:
        return JsonResponse({"error": "This book is already on loan"}, status=400)

    with transaction.atomic():
        Borrow.objects.create(book=book, member=member)
        book.available = False
        book.save(update_fields=["available"])

    return JsonResponse({"message": "Borrowed"}, status=201)
