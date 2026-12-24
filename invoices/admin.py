from django.contrib import admin
from .models import Invoice

# Register your models here.

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'customer_name', 'total_price', 'date', 'is_paid')
    list_filter = ('is_paid',)
    search_fields = ('customer_name',)

admin.site.register(Invoice, InvoiceAdmin)
