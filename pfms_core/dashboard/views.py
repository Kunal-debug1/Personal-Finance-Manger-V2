from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum
from django.utils import timezone
from transactions.models import Transaction
from bills.models import Bill
from goals.models import Goal

def home_view(request):
    """
    Public Home Page + User Summary if logged in
    """
    if request.user.is_authenticated:
        user = request.user

        # Handle both 'transaction_type' or 'type' field names
        income = Transaction.objects.filter(
            user=user, 
            **{('transaction_type' if 'transaction_type' in [f.name for f in Transaction._meta.fields] else 'type'): 'income'}
        ).aggregate(total=Sum('amount'))['total'] or 0

        expense = Transaction.objects.filter(
            user=user, 
            **{('transaction_type' if 'transaction_type' in [f.name for f in Transaction._meta.fields] else 'type'): 'expense'}
        ).aggregate(total=Sum('amount'))['total'] or 0

        savings = income - expense

        # Upcoming bill (if any)
        upcoming_bill = Bill.objects.filter(
            user=user, due_date__gte=timezone.now()
        ).order_by('due_date').first()

        context = {
            'income': income,
            'expense': expense,
            'savings': savings,
            'upcoming_bill': upcoming_bill,
        }
        return render(request, 'home.html', context)

    return render(request, 'home.html')


@login_required
def dashboard_home(request):
    """
    Authenticated Dashboard with detailed data
    """
    user = request.user

    # Get transactions safely
    transactions = Transaction.objects.filter(user=user).order_by('-date')

    # Handle field name dynamically
    t_field = 'transaction_type' if 'transaction_type' in [f.name for f in Transaction._meta.fields] else 'type'

    total_income = Transaction.objects.filter(user=user, **{t_field: 'income'}).aggregate(total=Sum('amount'))['total'] or 0
    total_expense = Transaction.objects.filter(user=user, **{t_field: 'expense'}).aggregate(total=Sum('amount'))['total'] or 0
    total_savings = total_income - total_expense

    # Fetch Goals and Bills
    goals = Goal.objects.filter(user=user)
    upcoming_bills = Bill.objects.filter(user=user, due_date__gte=timezone.now()).order_by('due_date')[:3]

    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'total_savings': total_savings,
        'transactions': transactions[:5],
        'goals': goals,
        'upcoming_bills': upcoming_bills,
    }
    return render(request, 'dashboard/home.html', context)
