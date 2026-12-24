"""Forms: checkout and order tracking."""
import re

from django import forms

PHONE_RE = re.compile(r"^0?1[0-9]{9}$")


class CheckoutForm(forms.Form):
    customer_name = forms.CharField(
        max_length=120,
        label="Full name",
        widget=forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
    )
    phone = forms.CharField(
        max_length=20,
        label="Mobile number",
        widget=forms.TextInput(attrs={"placeholder": "01xxxxxxxxx", "inputmode": "tel", "autocomplete": "tel"}),
    )
    city = forms.CharField(
        max_length=80,
        label="City / governorate",
        widget=forms.TextInput(attrs={"placeholder": "Damietta", "autocomplete": "address-level2"}),
    )
    address = forms.CharField(
        label="Address",
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Street, building, floor, landmark"}),
    )
    notes = forms.CharField(
        required=False,
        label="Notes",
        widget=forms.Textarea(attrs={"rows": 2, "placeholder": "Anything the courier should know"}),
    )

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip().replace(" ", "").replace("-", "")
        if not PHONE_RE.match(phone):
            raise forms.ValidationError("Enter an Egyptian mobile number, like 01019018111.")
        return phone


class TrackForm(forms.Form):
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
        return self.cleaned_data["phone"].strip().replace(" ", "").replace("-", "")
