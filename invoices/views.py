
from django.shortcuts import render, redirect
from .models import Invoice
from .forms import InvoiceForm
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from django.urls import reverse_lazy

# Add new invoice -->
# def add_invoice(request):
#     if request.method == 'POST':
#         form = InvoiceForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('show-invoices')
#     else:
#         form = InvoiceForm()

#     data = {
#         'form': form
#     }
#     return render(request, 'add_invoices.html', data)

#Add new invoice using class-based views -->
class AddInvoiceView(CreateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = 'add_invoice.html'
    success_url = reverse_lazy('show-invoices')

#home
def home(request):
    return render(request, 'home.html')

#invoices-> Display all invoices  -->
# def show_invoices(request):
#     invoices = Invoice.objects.all().order_by('-date')
#     data = {
#         'invoices': invoices
#     }
#     return render(request, 'invoices.html', data)

#Display all invoices using class-based views -->
class ListInvoiceView(ListView):
    model = Invoice
    template_name = 'invoices.html'
    context_object_name = 'invoices'
    ordering = ['-date']

#Update invoice using class-based views -->
class UpdateInvoiceView(UpdateView):
    model = Invoice
    form_class = InvoiceForm
    template_name = 'update_invoice.html'
    success_url = reverse_lazy('show-invoices')

#Delete invoice using class-based views -->
class DeleteInvoiceView(DeleteView):
    model = Invoice
    template_name = 'delete_invoice.html'
    success_url = reverse_lazy('show-invoices')

#customer name-> Display customer list -->
# def cust_name(request):
#     customers = Invoice.objects.values('customer_id', 'customer_name').distinct().order_by('customer_id')
#     data = {
#         'customers': customers
#     }
#     return render(request, 'cust_name.html', data)

#Display customer list using class-based views -->
class ListCustomerView(ListView):
    model = Invoice
    template_name = 'cust_name.html'
    context_object_name = 'customers'

    def get_queryset(self):
        return Invoice.objects.values('customer_id', 'customer_name').distinct().order_by('customer_id')