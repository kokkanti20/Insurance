from django import forms

class CSVUploadForm(forms.Form):
    file = forms.FileField(label="Insurance CSV file")

class SearchForm(forms.Form):
    name = forms.CharField(label="Patient Name", max_length=255)

class ChatForm(forms.Form):
    question = forms.CharField(
        label="Ask an insurance question",
        widget=forms.Textarea(attrs={"rows": 3}),
    )
