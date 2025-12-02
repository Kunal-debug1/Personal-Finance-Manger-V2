from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Bill
from .forms import BillForm

@login_required
def bill_list(request):
    bills = Bill.objects.filter(user=request.user).order_by('due_date')
    return render(request, 'bills/list.html', {'bills': bills})

@login_required
def bill_add(request):
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            bill = form.save(commit=False)
            bill.user = request.user
            bill.save()
            return redirect('bills:list')
    else:
        form = BillForm()
    return render(request, 'bills/add.html', {'form': form})

from django.core.mail import send_mail
from django.conf import settings

def send_bill_due_email(user_email, bill_amount, due_date):
    subject = "Bill Due Reminder"
    message = f"Hello! Your bill of ₹{bill_amount} is due on {due_date}. Please pay soon."
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [user_email]

    send_mail(subject, message, from_email, recipient_list, fail_silently=False)
