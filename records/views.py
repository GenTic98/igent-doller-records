
from django.shortcuts import render, redirect
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from .models import Transaction
from .forms import TransactionForm

@login_required
def index(request):
    form = TransactionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('/')

    qs = Transaction.objects.all()

    overall_credit = qs.filter(tx_type='Credit').aggregate(Sum('amount'))['amount__sum'] or 0
    overall_debit = qs.filter(tx_type='Debit').aggregate(Sum('amount'))['amount__sum'] or 0

    recent = qs[:50]

    return render(request,'records/index.html',{
        'form':form,
        'overall_credit':overall_credit,
        'overall_debit':overall_debit,
        'recent':recent
    })
