from django.contrib import admin

# Register your models here.
from .models import Book, Member, Loan

admin.site.register(Book)
admin.site.register(Member)
admin.site.register(Loan)
