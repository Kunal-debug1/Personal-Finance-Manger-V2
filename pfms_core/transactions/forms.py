from django import forms
from .models import Transaction

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['transaction_type', 'category', 'amount', 'description']  # removed 'date'

        widgets = {
            'transaction_type': forms.Select(attrs={'class': 'form-select'}),
            'category': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Salary, Groceries, Rent'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount (₹)'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Optional details about this transaction...'
            }),
        }

        labels = {
            'transaction_type': 'Transaction Type',
            'category': 'Category',
            'amount': 'Amount (₹)',
            'description': 'Description',
        }
