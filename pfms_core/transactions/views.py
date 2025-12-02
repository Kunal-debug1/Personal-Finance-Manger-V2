from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.utils import timezone
import json

from .models import Transaction
from .forms import TransactionForm


@login_required
def transactions_list(request):
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')

    # ✅ Correct field name: transaction_type
    total_income = transactions.filter(transaction_type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = transactions.filter(transaction_type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

    # ✅ Category-wise Expense
    category_data = (
        transactions.filter(transaction_type='expense')
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    categories = [item['category'] for item in category_data] if category_data else ["No Data"]
    category_amounts = [float(item['total']) for item in category_data] if category_data else [0]

    # ✅ Monthly Trend
    current_year = timezone.now().year
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_totals = []

    for month in range(1, 13):
        total = (
            transactions.filter(date__month=month, date__year=current_year)
            .aggregate(Sum('amount'))['amount__sum'] or 0
        )
        monthly_totals.append(float(total))

    context = {
        'transactions': transactions,
        'total_income': total_income,
        'total_expense': total_expense,
        'categories': json.dumps(categories),
        'category_amounts': json.dumps(category_amounts),
        'months': json.dumps(months),
        'monthly_totals': json.dumps(monthly_totals),
    }

    return render(request, 'transactions/list.html', context)


@login_required
def transaction_add(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('transactions:list')
    else:
        form = TransactionForm()
    return render(request, 'transactions/add.html', {'form': form})
