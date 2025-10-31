
from django import forms
from .models import Transaction
class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['category','tx_type','description','amount','tx_date']
        widgets = {
            'tx_date': forms.DateInput(attrs={'type': 'date'})
        }
