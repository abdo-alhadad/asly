"""The two forms the shop needs: checkout, and order tracking."""

import re

from django import forms

# An Egyptian mobile number: 11 digits starting 01, or the same with a leading 0 dropped.
EGYPTIAN_MOBILE = re.compile(r"^0?1[0-9]{9}$")


def clean_phone_number(value: str) -> str:
    """Drop the spaces and dashes people type, and check the number looks Egyptian."""
    phone = value.strip().replace(" ", "").replace("-", "")
    if not EGYPTIAN_MOBILE.match(phone):
        raise forms.ValidationError("Enter an Egyptian mobile number, like 01019018111.")
    return phone


class CheckoutForm(forms.Form):
    """Name, mobile, city and address: everything the courier needs."""

    customer_name = forms.CharField(
        max_length=120,
        label="Full name",
        widget=forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
    )
    phone = forms.CharField(
        max_length=20,
        label="Mobile number",
        widget=forms.TextInput(
            attrs={"placeholder": "01xxxxxxxxx", "inputmode": "tel", "autocomplete": "tel"}
        ),
    )
    city = forms.CharField(
        max_length=80,
        label="City / governorate",
        widget=forms.TextInput(attrs={"placeholder": "Damietta", "autocomplete": "address-level2"}),
    )
    address = forms.CharField(
        label="Address",
        widget=forms.Textarea(
            attrs={"rows": 3, "placeholder": "Street, building, floor, landmark"}
        ),
    )
    notes = forms.CharField(
        required=False,
        label="Notes",
        widget=forms.Textarea(attrs={"rows": 2, "placeholder": "Anything the courier should know"}),
    )

    def clean_phone(self):
        return clean_phone_number(self.cleaned_data["phone"])


class TrackForm(forms.Form):
    """The order number plus the mobile number it was placed with."""

    number = forms.CharField(
        max_length=20,
        label="Order number",
        widget=forms.TextInput(attrs={"placeholder": "ASLY-1001", "autocomplete": "off"}),
    )
    phone = forms.CharField(
        max_length=20,
        label="Mobile number",
        widget=forms.TextInput(attrs={"placeholder": "01xxxxxxxxx", "inputmode": "tel"}),
    )

    def clean_number(self):
        return self.cleaned_data["number"].strip().upper()

    def clean_phone(self):
        # Not validated as strictly as at checkout: older orders may hold a shorter number.
        return self.cleaned_data["phone"].strip().replace(" ", "").replace("-", "")
