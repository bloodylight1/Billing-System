from django import forms
from .models import Invoice

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['customer_id', 'customer_name', 'total_price', 'is_paid']

    class validators:
        def clean_total_price(self):
            total_price = self.cleaned_data.get('total_price')
            if total_price <= 0:
                raise forms.ValidationError("Total price must be greater than zero.")
            return total_price