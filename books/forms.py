from django import forms

class BookForm(forms.Form):
    title=forms.CharField()
    author= forms.CharField()
    price = forms.CharField()
    pages = forms.CharField()
    language = forms.CharField()

#
from books.models import Book


class BookForm(forms.ModelForm): #for making the code simpler
    class Meta:
        model=Book
        fields='__all__'
