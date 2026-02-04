from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile, Expense
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from decimal import Decimal
import csv, json
from django.http import HttpResponse

# Create your views here.

@login_required
def home(request):
    profiles = Profile.objects.filter( user = request.user ).first()
    expenses = Expense.objects.filter( user = request.user )
    
    #labels = []
    #data = []
    
    #queryset = Profile.objects.order_by('-expense').filter(user = request.user)
    #for profile in queryset:
        #labels.append(profile.user.username)
        #data.append(float(profile.expense))
    
    labels = ['Balance', 'Expenses', 'Income']
    data = [
        float(profiles.balance),
        float(profiles.expense),
        float(profiles.income),
    ]
    
    if profiles.balance < 500 :
        messages.error(request, 'Your balance is below the minimum balance of $500.') 
    return render(request, 'core/home.html', {'expenses': expenses, 'profiles': profiles, 'labels': labels, 'data': data })

def create_audit(request):
    profiles = get_object_or_404( Profile, user = request.user )
    if request.method == 'POST':
        name = request.POST.get('name')
        expense = request.POST.get('expense')
        amount = request.POST.get('amount')
        expense = Expense.objects.create(
            user = request.user,
            name = name,
            amount = amount,
            expense_type = expense,
        )
        expense.save()
        
        if expense.expense_type == 'NEGETIVE':
            profiles.expense += Decimal(amount)
            profiles.balance -= Decimal(amount)
        else:
            profiles.balance += Decimal(amount)

        profiles.save()
        messages.success(request, 'This audit has been added to the datatbase as record.')
        
        
        return redirect('home')
    return render(request, 'core/create_audit.html',{'profiles': profiles})

def create_income(request):
    profiles = get_object_or_404( Profile, user = request.user )
    if request.method == 'POST':
        income = request.POST.get('income')
        profiles.income += Decimal(income)
        profiles.save()
        messages.success(request, 'Your Income has been added.')
        return redirect('home')
    return render(request, 'core/create_income.html')

def download_expense_csv(request):
    response = HttpResponse(
        content_type = 'text/csv', 
        headers = {"Content-Disposition": 'attachment; filename = "expense_statement.csv"'},
    )
    writer = csv.writer(response)
    
    writer.writerow(['Name', 'Expense Type', 'Expense Amount']) #csv header headings
    expenses = Expense.objects.all().values_list('name', 'expense_type', 'amount')
    for expense in expenses:
        writer.writerow(expense)
    return response