from django import forms
from .models import Bill


class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = ['title', 'category', 'amount', 'due_date', 'is_paid']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter bill name (e.g., Electricity Bill)'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount'
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'is_paid': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

        labels = {
            'title': 'Bill Title',
            'category': 'Bill Category',
            'amount': 'Amount (₹)',
            'due_date': 'Due Date',
            'is_paid': 'Mark as Paid',
        }

    def clean_amount(self):
        """Ensure amount is positive."""
        amount = self.cleaned_data.get('amount')
        if amount <= 0:
            raise forms.ValidationError("Amount must be greater than 0.")
        return amount

    def clean_due_date(self):
        """Ensure due date is not in the past."""
        due_date = self.cleaned_data.get('due_date')
        from django.utils import timezone
        if due_date < timezone.now().date():
            raise forms.ValidationError("Due date cannot be in the past.")
        return due_date
