
from django import forms
from accounts.models import User
from catalog.models import BookCopy


class CheckoutForm(forms.Form):

    member = forms.ModelChoiceField(
        queryset=User.objects.filter(
            role=User.Role.MEMBER,
            is_active=True
        )
    )

    book_copy = forms.ModelChoiceField(
        queryset=BookCopy.objects.filter(
            status=BookCopy.Status.AVAILABLE
        ).select_related("book")
    )
