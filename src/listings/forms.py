from django import forms
from .models import Listing


class ListingForm(forms.ModelForm):
    photos = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Paste photo URLs separated by commas"
            }
        )
    )
    class Meta:
        model = Listing
        fields = ["title", "location", "price", "link", "description", "photos"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "location": forms.TextInput(attrs={"class": "form-control"}),
            "price": forms.TextInput(attrs={"class": "form-control"}),
            "link": forms.URLInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),
        }

    def clean_photos(self):
        data = self.cleaned_data.get("photos")
        if isinstance(data, str):
            return [
                url.strip()
                for url in data.split(",")
                if url.strip()
            ]
        return data

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.photos:
            self.initial['photos'] = ", ".join(self.instance.photos)
